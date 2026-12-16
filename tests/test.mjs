import * as ort from '../extension/ort.wasm.min.mjs'
import {parse} from '../extension/parser.mjs'
import fs from 'node:fs'
import assert from 'node:assert/strict'
ort.env.wasm.numThreads=1
const session=await ort.InferenceSession.create(fs.readFileSync('extension/model.onnx'))
const cfg=JSON.parse(fs.readFileSync('extension/config.json'))
for(const text of ['dai malai black tshirt XL 2 ota\nani white hoodie M 1 ota pathaidinu\nbiratnagar 5 ma COD','मलाई कालो हुडी M २ वटा पठाइदिनु धरान ५ मा सीओडी','dai red kurta price kati ho','cancel black shirt 2 ota','change gardinu blue shirt L','bag chaiyo','namaste','I do not want this order','xl blue hoodie 3 pcs and red cap 2 pcs ktm 4 cash on delivery','dai hoodie price?', 'send me 1 green bag to Pokhara ward 9 esewa']){
  const r=await parse(text,cfg,session,ort)
  console.log(text, r.intent, JSON.stringify(r.order))
  if(text.startsWith('dai malai'))assert.deepEqual(r.order,{items:[{product:'T-shirt',color:'Black',size:'XL',quantity:2},{product:'Hoodie',color:'White',size:'M',quantity:1}],location:'Biratnagar-5',payment:'COD'})
}
