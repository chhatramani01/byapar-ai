import gzip,json,numpy as np,onnxruntime as ort
from collections import Counter
cfg=json.load(open('model/config.json'))
opts=ort.SessionOptions()
opts.intra_op_num_threads=4
session=ort.InferenceSession('model/model.onnx',opts)
rows=[json.loads(l) for l in gzip.open('data/test.jsonl.gz')]
stats=Counter()
with open('tests/predictions.jsonl','w') as f:
    for offset in range(0,len(rows),128):
        batch=rows[offset:offset+128]
        x=np.zeros((len(batch),48),dtype=np.int64)
        x[:,0]=2
        for i,r in enumerate(batch):
            for j,w in enumerate(r['text'].split(),1):
                x[i,j]=cfg['vocab'].get(str(int(w)) if w.isdecimal() else w.lower(),1)
        a,b=session.run(None,{'ids':x})
        for r,p,q in zip(batch,a,b):
            gold=r['tags']
            pred=[cfg['labels'][i] for i in p.argmax(-1)[1:len(gold)+1]]
            hit=cfg['intents'][q.argmax()]==r['intent']
            stats['intent']+=int(hit)
            stats['exact']+=int(hit and pred==gold)
            for g,h in zip(gold,pred):
                stats['tp']+=int(g==h!='O')
                stats['predicted']+=int(h!='O')
                stats['gold']+=int(g!='O')
            f.write(json.dumps([r,p.argmax(-1).tolist(),int(q.argmax())])+'\n')
print(json.dumps(dict(test=len(rows),intent_accuracy=stats['intent']/len(rows),joint_sequence_accuracy=stats['exact']/len(rows),tag_micro_f1=2*stats['tp']/(stats['gold']+stats['predicted'])),indent=2))
