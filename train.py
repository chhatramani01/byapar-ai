import torch, json, gzip, numpy as np, time, os, math
from torch import nn
torch.manual_seed(73)
torch.set_num_threads(5)
D=224
N=48
device='cuda' if torch.cuda.is_available() else 'cpu'
cfg=json.load(open('model/config.json'))
vocab={'<pad>':0,'<unk>':1,'<cls>':2}
def norm(t):
    return str(int(t)) if t.isdecimal() else t.lower()
def read(split):
    rows=[]
    with gzip.open('data/'+split+'.jsonl.gz','rt') as f:
        for line in f:
            a=json.loads(line);x=[2];y=[-100]
            for w,l in zip(a['text'].split(),a['tags'],strict=True):
                w=norm(w)
                x.append(vocab.setdefault(w,len(vocab)) if split=='train' else vocab.get(w,1))
                y.append(cfg['labels'].index(l))
            assert len(x)<=N
            rows.append((x+[0]*(N-len(x)),y+[-100]*(N-len(y)),cfg['intents'].index(a['intent'])))
    return tuple(torch.tensor(z,device=device) for z in zip(*rows))
class Block(nn.Module):
    def __init__(self):
        super().__init__()
        self.qkv=nn.Linear(D,3*D)
        self.proj=nn.Linear(D,D)
        self.ln=nn.LayerNorm(D)
        self.ff=nn.Sequential(nn.Linear(D,4*D),nn.GELU(),nn.Linear(4*D,D))
        self.out=nn.LayerNorm(D)
    def forward(self,x,mask):
        b,n,_=x.shape
        q,k,v=self.qkv(x).reshape(b,n,3,4,D//4).permute(2,0,3,1,4).unbind(0)
        a=(q@k.transpose(-1,-2)/math.sqrt(D//4)+mask).softmax(-1)
        z=self.ln(x+self.proj((a@v).transpose(1,2).reshape(b,n,D)))
        return self.out(z+self.ff(z))
class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.emb=nn.Embedding(len(vocab),D)
        self.pos=nn.Embedding(N,D)
        self.layers=nn.ModuleList([Block(),Block()])
        self.tags=nn.Linear(D,len(cfg['labels']))
        self.intent=nn.Linear(D,4)
    def forward(self,x):
        h=self.emb(x)+.25*self.pos.weight[:x.size(1)]
        for block in self.layers:h=block(h,(x==0)[:,None,None,:].float()*-10000.)
        return self.tags(h),self.intent(h[:,0])
if __name__=='__main__':
    x,y,t=read('train')
    vx,vy,vt=read('dev')
    cfg.update(vocab=vocab,length=N)
    json.dump(cfg,open('model/config.json','w'),ensure_ascii=False)
    net=Net().to(device)
    print(device,sum(p.numel() for p in net.parameters()),flush=True)
    opt=torch.optim.AdamW(net.parameters(),lr=.0007)
    loss=nn.CrossEntropyLoss()
    start=time.time()
    for epoch in range(int(os.getenv('EPOCHS','1'))):
        net.train()
        for step,idx in enumerate(torch.randperm(len(t),device=device).split(128)):
            z=x[idx];n=int(z.ne(0).sum(1).max());z=z[:,:n]
            a,b=net(z)
            err=loss(a.transpose(1,2),y[idx,:n])+loss(b,t[idx])
            opt.zero_grad();err.backward()
            nn.utils.clip_grad_norm_(net.parameters(),1.)
            opt.step()
            if step%100==0 or step==1406:
                net.eval()
                with torch.no_grad():
                    p,q=net(vx[:512])
                    print(epoch,step,round(time.time()-start,1),round(err.item(),4),((p.argmax(-1)==vy[:512])|(vy[:512]==-100)).all(1).float().mean().item(),(q.argmax(-1)==vt[:512]).float().mean().item(),flush=True)
                torch.save(net.state_dict(),'model/snapshot.tmp')
                os.replace('model/snapshot.tmp','model/weights.pt')
                net.train()
