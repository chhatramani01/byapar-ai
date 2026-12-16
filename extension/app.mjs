import * as ort from './ort.wasm.min.mjs'
import {parse} from './parser.mjs'
const $=id=>document.getElementById(id)
ort.env.wasm.numThreads=1
ort.env.wasm.wasmPaths=new URL('./',import.meta.url).href
let model
function reset(){$('result').hidden=true;$('status').textContent='Review each draft. Nothing is sent or saved.'}
$('msg').oninput=reset
$('sample').onclick=()=>{reset();$('msg').value='dai malai black tshirt XL 2 ota\nani white hoodie M 1 ota pathaidinu\nbiratnagar 5 ma COD'}
if(!globalThis.chrome?.scripting)$('selection').hidden=true
$('selection').onclick=async()=>{
  try{
    const [t]=await chrome.tabs.query({active:true,currentWindow:true})
    const [s]=await chrome.scripting.executeScript({target:{tabId:t.id},func:()=>window.getSelection().toString()})
    if(!s.result)throw Error()
    reset();$('msg').value=s.result
  }catch{$('status').textContent='Select chat text on the page first, or paste it here.'}
}
function field(parent,k,v){
  const label=document.createElement('label'),el=document.createElement('input')
  label.textContent=k;el.name=k;el.value=v??''
  if(k==='quantity'){el.type='number';el.min='1';el.max='999'}
  label.append(el);parent.append(label)
}
function row(item){
  const line=document.createElement('div')
  for(const key of ['product','color','size','quantity'])field(line,key,item[key])
  const del=document.createElement('button');del.textContent='×';del.title='Remove item';del.onclick=()=>line.remove()
  line.append(del);$('rows').append(line)
}
$('add').onclick=()=>row({})
$('clear').onclick=()=>{reset();$('msg').value='';$('rows').replaceChildren();$('details').replaceChildren()}
$('run').onclick=async()=>{
  reset();$('run').disabled=true;$('status').textContent='Reading locally…'
  const text=$('msg').value
  try{
    model??=Promise.all([fetch('./config.json').then(r=>r.json()),ort.InferenceSession.create('./model.onnx',{executionProviders:['wasm']})])
    const [cfg,session]=await model
    const {intent,order,warnings}=await parse(text,cfg,session,ort)
    if(text!==$('msg').value)return
    $('intent').textContent=intent.toUpperCase()+' · Review draft'
    $('rows').replaceChildren();$('details').replaceChildren()
    order.items.forEach(row)
    for(const k of ['location','payment'])field($('details'),k,order[k])
    $('warning').textContent=warnings.join(' · ')
    $('status').textContent='Check fields against the original before export.'
    $('result').hidden=false
    $('result').dataset.intent=intent
  }catch(e){model=null;$('status').textContent=e.message}
  finally{$('run').disabled=false}
}
function values(node){
  return Object.fromEntries([...node.querySelectorAll('input')].filter(e=>e.value.trim()).map(e=>[e.name,e.type==='number'?Number(e.value):e.value.trim()]))
}
function exportJSON(){
  const items=[...$('rows').children].map(values)
  if(!items.length||items.some(a=>!a.product||!Number.isInteger(a.quantity)||a.quantity<1||a.quantity>999))throw Error('Enter a product and whole quantity (1–999) for each item.')
  const intent=$('result').dataset.intent
  return JSON.stringify({...intent==='order'?{}:{intent},items,location:null,payment:null,...values($('details'))},null,2)
}
$('copy').onclick=async()=>{try{await navigator.clipboard.writeText(exportJSON());$('status').textContent='Copied draft JSON.'}catch(e){$('status').textContent=e.message}}
$('save').onclick=()=>{try{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([exportJSON()],{type:'application/json'}));a.download='byapar-draft.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),10000)}catch(e){$('status').textContent=e.message}}
