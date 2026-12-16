import {copyFileSync as copy} from 'node:fs'
for(const name of ['ort.wasm.min.mjs','ort-wasm-simd-threaded.wasm','ort-wasm-simd-threaded.mjs'])copy('node_modules/onnxruntime-web/dist/'+name,'extension/'+name)
for(const name of ['config.json','model.onnx'])copy('model/'+name,'extension/'+name)
