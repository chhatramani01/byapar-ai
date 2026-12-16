import {parse,tokenize} from '../extension/parser.mjs'
import fs from 'node:fs'
import assert from 'node:assert/strict'
const cfg=JSON.parse(fs.readFileSync('model/config.json'))
let num=0,hits=0
const one=(v,n)=>Array.from({length:n},(_,i)=>Number(i===v))
for(const line of fs.readFileSync('tests/predictions.jsonl','utf8').trim().split('\n')){
  const [r,t,i]=JSON.parse(line)
  assert.equal(tokenize(r.text).length,r.tags.length)
  const result=await parse(r.text,cfg,{run:async()=>({tags:{data:t.flatMap(a=>one(a,cfg.labels.length))},intent:{data:one(i,4)}})},{Tensor:class{}})
  num++
  try{assert.deepEqual(result.order,{items:r.items,location:r.location,payment:r.payment});assert.equal(result.intent,r.intent);hits++}catch{}
}
console.log(JSON.stringify({num,hits,end_to_end:hits/num}))
