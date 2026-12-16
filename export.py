import train,torch,onnx,onnxruntime as ort,numpy as np,os,shutil
train.vocab.update(train.cfg['vocab'])
net=train.Net()
net.load_state_dict(torch.load('model/weights.pt',map_location='cpu',weights_only=True))
net.eval()
x=torch.randint(0,len(train.vocab),(3,48))
torch.onnx.export(net,(x,),'model/model.onnx',input_names=['ids'],output_names=['tags','intent'],opset_version=17,dynamo=False,dynamic_axes={'ids':{0:'batch'},'tags':{0:'batch'},'intent':{0:'batch'}})
onnx.checker.check_model('model/model.onnx')
s=ort.InferenceSession('model/model.onnx')
for a,b in zip(net(x),s.run(None,{'ids':x.numpy()})):
    np.testing.assert_allclose(a.detach().numpy(),b,atol=1e-4)
for f in ['model.onnx','config.json']:shutil.copy('model/'+f,'extension/'+f)
print(os.stat('model/model.onnx').st_size)
