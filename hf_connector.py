"""Publish the two Byapar repositories from a reviewed checksum manifest."""
import hashlib
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OWNER = "chhatramani"
REPOS = {"data": ("dataset", "byapar-orders"), "model": ("model", "byapar-ai")}
OLD_CARD = "59aa828a76d6920045de8423c48e73894ce567f3ae37220451801b7238a727b1"
FILES = {
    "data": {"train.jsonl.gz", "dev.jsonl.gz", "test.jsonl.gz", "README.md"},
    "model": {"model.onnx", "config.json", "metrics.json", "parser-metrics.json", "README.md"}
}

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def validate():
    manifest = {}
    for line in (ROOT / "release.sha256").read_text().splitlines():
        value, path = line.split()
        if path in manifest:
            raise ValueError("Duplicate file")
        manifest[path] = value
    if set(manifest) != {f"{k}/{f}" for k, names in FILES.items() for f in names}:
        raise ValueError("Unexpected release files")
    for name, value in manifest.items():
        path = ROOT / name
        if path.resolve() != path or digest(path) != value:
            raise ValueError("Invalid local file: " + name)
    return manifest

def publish(api):
    from huggingface_hub import CommitOperationAdd
    expected = validate()
    if api.whoami().get("name") != OWNER:
        raise PermissionError("Wrong Hugging Face account")
    plans = []
    for folder, (kind, slug) in REPOS.items():
        rid = f"{OWNER}/{slug}"
        args = dict(repo_id=rid, repo_type=kind)
        api.create_repo(**args, private=False, exist_ok=True)
        info = api.repo_info(**args)
        if info.private or info.id != rid or getattr(info, 'gated', False):
            raise PermissionError("Destination must be public and ungated")
        existing = set(api.list_repo_files(**args, revision=info.sha))
        operations = []
        for name in sorted(FILES[folder]):
            key = folder + "/" + name
            if name in existing:
                old = digest(api.hf_hub_download(**args, filename=name, revision=info.sha))
                if old == expected[key]:
                    continue
                if not (key == "model/README.md" and old == OLD_CARD):
                    raise RuntimeError("Unexpected upstream change: " + key)
            operations.append(CommitOperationAdd(path_in_repo=name, path_or_fileobj=str(ROOT / key)))
        plans.append((args, folder, info.sha, operations))
    for args, folder, sha, ops in plans:
        if ops:
            sha = api.create_commit(**args, operations=ops, parent_commit=sha,
                                    commit_message="Publish verified Byapar AI release").oid
        for name in sorted(FILES[folder]):
            path = api.hf_hub_download(**args, filename=name, revision=sha,
                                       force_download=True, token=False)
            if digest(path) != expected[folder + "/" + name]:
                raise RuntimeError("Public verification failed: " + name)
        print("Verified", args["repo_type"], args["repo_id"], sha, flush=True)

if __name__ == "__main__":
    print("Checked", len(validate()), "release files.")
    if sys.argv[1:] == ["--publish"]:
        token = os.environ.get("HF_TOKEN", "").strip()
        if not token:
            sys.exit("Missing HF_TOKEN repository secret. No uploads attempted.")
        from huggingface_hub import HfApi
        publish(HfApi(endpoint="https://huggingface.co", token=token))
    elif sys.argv[1:]:
        sys.exit("Use --publish or no arguments for local validation")
