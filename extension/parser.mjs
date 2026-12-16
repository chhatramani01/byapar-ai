// Shared browser and Node inference. All input stays with the caller.
const best = a => a.indexOf(Math.max(...a))
export function tokenize(text){
  return text.toLowerCase().normalize('NFC')
    .replace(/[०-९]/g,c=>String(c.charCodeAt(0)-2406))
    .replace(/cash\s+on\s+delivery/g,'cod').replace(/t[ -]shirt(s)?\b/g,'tshirt')
    .replace(/(\d+)(ota|pcs|वटा)/gu,'$1 $2')
    .replace(/(\d+)(मा)/gu,'$1 $2')
    .replace(/\b(hoodie|shirt|jacket|sweater|bag|cap)s\b/g,'$1')
    .match(/[\p{L}\p{M}0-9]+|\+/gu)??[]
}
export async function parse(text,cfg,session,ort){
  const words=tokenize(text)
  if(!words.length || words.length>=cfg.length) throw Error('Use 1–47 words. Split longer chats into individual requests.')
  const ids=new BigInt64Array(cfg.length)
  ids[0]=2n
  words.forEach((w,i)=>ids[i+1]=BigInt(Object.hasOwn(cfg.vocab,w)?cfg.vocab[w]:1))
  const pred=await session.run({ids:new ort.Tensor('int64',ids,[1,cfg.length])})
  let intent=cfg.intents[best(pred.intent.data)]
  const plain=words.join(' ')
  if(/\b(cancel|napauthaunu|don't send|do not want|don't want|nachaahine)\b|रद्द/u.test(plain)) intent='cancel'
  else if(/\b(exchange|change|ferna)\b|बदल्नु/u.test(plain)) intent='change'
  else if(/\b(price|available|stock|kati|cost)\b|कति/u.test(plain)) intent='inquiry'
  const items=[],warnings=new Set()
  let item={},city=null,ward=null,payment=null
  const finish=()=>{if(item.product)items.push(item);else if(Object.keys(item).length)warnings.add('Unmatched item details');item={}}
  const tags=words.map((w,i)=>{
    const n=cfg.labels.length, offset=(i+1)*n
    return cfg.labels[best(pred.tags.data.slice(offset,offset+n))]
  })
  words.forEach((w,i)=>{
    let k=tags[i]
    for(const [key,map] of Object.entries(cfg.lookup)) if(Object.hasOwn(map,w))k=key
    if(['ani','ra','and','plus','र','अनि','+'].includes(w)){finish();return}
    if(/^\d+$/.test(w)){
      if(city||['ward','वडा'].includes(words[i-1])) k='ward'
      else if(['ota','pcs','वटा','ta'].includes(words[i+1]))k='quantity'
      if(k==='ward'&&+w>0&&+w<=99){if(ward)warnings.add('Multiple ward numbers');ward=+w}
      else if(k==='quantity'&&+w>0&&+w<=99){if(item.quantity)warnings.add('Conflicting quantities');item.quantity=+w}
      else warnings.add('Check unassigned numbers')
      return
    }
    if(!Object.hasOwn(cfg.lookup[k]||{},w)){
      if(!Object.hasOwn(cfg.vocab,w))warnings.add('Some words are outside the catalog')
      return
    }
    const v=cfg.lookup[k][w]
    if(k==='payment'){if(payment)warnings.add('Check payment');payment=v}
    else if(k==='city'){if(city)warnings.add('Check delivery city');city=v}
    else {
      if(item[k]){warnings.add('Check item grouping');if(k==='product')finish()}
      item[k]=v
    }
  })
  finish()
  if(!items.length){warnings.add('No catalog item found');if(intent==='order')intent='unknown'}
  if(items.some(x=>!x.quantity))warnings.add('Confirm missing quantities')
  if(!city||!payment)warnings.add('Confirm delivery and payment')
  if(intent!=='order')warnings.add('Review intent before using this draft')
  return {intent,order:{items,location:city?city+(ward?'-'+ward:''):null,payment},warnings:[...warnings],tags}
}
