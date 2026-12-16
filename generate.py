"""Deterministic synthetic retail conversations. No customer records."""
import random,json,gzip,hashlib
from pathlib import Path
r=random.Random(1024)
pick=r.choice
cats={
'product':'T-shirt:tshirt,tee,t-shirt,टिसर्ट Hoodie:hoodie,hudi,हुडी Shirt:shirt,सर्ट Jeans:jeans,जिन्स Jacket:jacket,ज्याकेट Kurta:kurta,कुर्ता Sweater:sweater,स्वेटर Shorts:shorts Trouser:trouser,pant Shoes:shoes,jutta,जुत्ता Dress:dress,ड्रेस Cap:cap,topi Bag:bag,jhola,झोला Saree:saree,sari,साडी Sneakers:sneakers Socks:socks,moja',
'color':'Black:black,kalo,कालो White:white,seto,सेतो Red:red,rato,रातो Blue:blue,nilo,नीलो Green:green,hariyo,हरियो Pink:pink,गुलाबी Grey:grey,gray Yellow:yellow,pahelo Purple:purple Brown:brown Navy:navy Orange:orange',
'size':'XS S M L XL XXL 3XL',
'city':'Biratnagar:biratnagar,brt,विराटनगर Kathmandu:kathmandu,ktm,काठमाडौं Pokhara:pokhara,पोखरा Lalitpur:lalitpur,patan Dharan:dharan,धरान Butwal:butwal,बुटवल Chitwan:chitwan Janakpur:janakpur Hetauda:hetauda Bhaktapur:bhaktapur Nepalgunj:nepalgunj Itahari:itahari Birgunj:birgunj Dhangadhi:dhangadhi Damak:damak Banepa:banepa',
'payment':'COD:cod,सीओडी eSewa:esewa,इसेवा Khalti:khalti,खल्ती Fonepay:fonepay prepaid:prepaid'}
lookup={}
for k,v in cats.items():
    lookup[k]={}
    for group in v.split():
        name,_,variants=group.partition(':')
        for a in (variants or name).split(','):lookup[k][a.lower()]=name
labels=['O',*cats,'quantity','ward','join']
intents=['order','inquiry','cancel','change']
Path('data').mkdir(exist_ok=True)
Path('model').mkdir(exist_ok=True)
json.dump(dict(lookup=lookup,labels=labels,intents=intents),open('model/config.json','w'),ensure_ascii=False)
def num(n):
    s=str(r.randint(1,n))
    return s if r.random()<.8 else s.translate(str.maketrans('0123456789','०१२३४५६७८९'))
def row(split):
    intent=r.choices(intents,[70,14,8,8])[0]
    phrases={'order':['pathaidinu','send please','पठाइदिनु','book gardinu','order garna cha','chaiyo','deliver garnu','confirm','dinus'],'inquiry':['price kati ho','available cha','कति पर्छ','in stock','kati parcha'],'cancel':['cancel gardinu','cancel','रद्द गर्नु','napauthaunu'],'change':['change gardinu','size ferna','exchange','बदल्नु']}
    start=pick({'train':['dai malai','didi','hello','नमस्ते','malai','please','','भाइ','yo','mero lagi'],'dev':['hey hajur','la malai'],'test':['hajur malai','sathi','hello dai please','ल मलाई']}[split])
    tokens=[];tags=[]
    def put(s,k='O'):
        for w in s.split():tokens.append(w);tags.append(k)
    put(start)
    items=[]
    for i in range(pick([1,1,1,2,2,3])):
        if i:put(pick(['ani','ra','and','plus','र','अनि','+']),'join')
        fields={k:pick(list(lookup[k])) for k in ['product','color','size']}
        fields['quantity']=num(6)
        for k,p in [('color',.15),('size',.18),('quantity',.15)]:
            if r.random()<p:del fields[k]
        order=pick(['color product size quantity','quantity color product size','product color size quantity','size color product quantity','product size color quantity'] if split!='test' else ['color product size quantity','quantity size color product','product quantity color size'])
        for k in order.split():
            if k in fields:
                put(fields[k],k)
                if k=='quantity':put(pick(['ota','pcs','वटा','','ta']))
        items.append({k:lookup[k][v] if k in lookup else int(v) for k,v in fields.items()})
    put(pick(phrases[intent]))
    city=pay=None
    if r.random()<.84:
        a=pick(list(lookup['city']));put(a,'city');city=lookup['city'][a]
        if r.random()<.74:
            w=num(32);put(pick(['ward','','','वडा']));put(w,'ward');city+='-'+str(int(w))
        put(pick(['ma','मा','','delivery']))
    if r.random()<.78:
        a=pick(list(lookup['payment']));put(a,'payment');pay=lookup['payment'][a]
    return dict(text=' '.join(tokens),tags=tags,intent=intent,items=items,location=city,payment=pay)
seen=set()
for split,n in [('train',180000),('dev',10000),('test',10000)]:
    with gzip.open('data/'+split+'.jsonl.gz','wt',encoding='utf8') as f:
        for i in range(n):
            while True:
                a=row(split);key=a['text']
                if key not in seen:break
            seen.add(key)
            f.write(json.dumps(dict(id=f'{split}-{i}',**a),ensure_ascii=False)+'\n')
    print(split,n,flush=True)
