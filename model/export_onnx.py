#!/usr/bin/env python3
"""Export best.pt to FP32 ONNX, verify PyTorch/ONNX parity, benchmark CPU.
INT8 dynamic quantization is attempted and reported honestly if it fails.
Usage: python export_onnx.py --run runs/pilot1"""
import argparse, json, os, time
import numpy as np
import torch
from model import ByaparEncoder, parameter_count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    args = ap.parse_args()
    ck = torch.load(os.path.join(args.run, "best.pt"), map_location="cpu")
    model = ByaparEncoder(vocab_size=ck["vocab"]).eval()
    model.load_state_dict(ck["model"])
    ids = torch.randint(3, ck["vocab"], (1, 128))
    mask = torch.ones_like(ids)
    fp32 = os.path.join(args.run, "model_fp32.onnx")
    torch.onnx.export(model, (ids, mask), fp32,
                      input_names=["input_ids", "attention_mask"],
                      output_names=["status_logits", "span_logits"],
                      dynamic_axes={"input_ids": {0: "b", 1: "t"},
                                    "attention_mask": {0: "b", 1: "t"},
                                    "status_logits": {0: "b"},
                                    "span_logits": {0: "b", 1: "t"}},
                      opset_version=17, dynamo=False)
    import onnxruntime as ort
    sess = ort.InferenceSession(fp32, providers=["CPUExecutionProvider"])
    with torch.no_grad():
        s_pt, sp_pt = model(ids, mask)
    s_ox, sp_ox = sess.run(None, {"input_ids": ids.numpy(),
                                  "attention_mask": mask.numpy()})
    parity = float(max(np.abs(s_pt.numpy() - s_ox).max(),
                       np.abs(sp_pt.numpy() - sp_ox).max()))
    for _ in range(3):
        sess.run(None, {"input_ids": ids.numpy(), "attention_mask": mask.numpy()})
    times = []
    for _ in range(30):
        t0 = time.perf_counter()
        sess.run(None, {"input_ids": ids.numpy(), "attention_mask": mask.numpy()})
        times.append((time.perf_counter() - t0) * 1000)
    times.sort()
    report = {"parameters": parameter_count(model), "vocab": ck["vocab"],
              "fp32_onnx_bytes": os.path.getsize(fp32),
              "parity_max_abs_diff": parity,
              "cpu_128tok_p50_ms": times[len(times) // 2],
              "cpu_128tok_p95_ms": times[int(len(times) * 0.95) - 1]}
    try:
        from onnxruntime.quantization import quantize_dynamic, QuantType
        int8 = os.path.join(args.run, "model_int8.onnx")
        quantize_dynamic(fp32, int8, weight_type=QuantType.QInt8)
        report["int8_onnx_bytes"] = os.path.getsize(int8)
    except Exception as e:  # report, never fabricate
        report["int8_error"] = str(e)
    print(json.dumps(report, indent=1))
    with open(os.path.join(args.run, "onnx_report.json"), "w") as f:
        json.dump(report, f, indent=1)


if __name__ == "__main__":
    main()
