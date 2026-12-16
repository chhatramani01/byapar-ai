"""Upload only the public release files with an authenticated HF account."""
from huggingface_hub import HfApi,hf_hub_download
from pathlib import Path
import hashlib
api=HfApi()
assert api.whoami()['name']=='chhatramani'
for folder,kind,name,files in [
 ('model','model','byapar-ai',['config.json','model.onnx','README.md','metrics.json','parser-metrics.json']),
 ('data','dataset','byapar-orders',['train.jsonl.gz','dev.jsonl.gz','test.jsonl.gz','README.md'])]:
    rid='chhatramani/'+name
    api.create_repo(rid,repo_type=kind,private=False,exist_ok=True)
    assert not api.repo_info(rid,repo_type=kind).private
    existing=set(api.list_repo_files(rid,repo_type=kind))
    for file in existing.intersection(files)-{'README.md'}:
        if Path(hf_hub_download(rid,file,repo_type=kind)).read_bytes()!=Path(folder,file).read_bytes():
            raise ValueError('Unexpected existing artifact '+file)
    info=api.upload_folder(repo_id=rid,repo_type=kind,folder_path=folder,allow_patterns=files)
    for f in files:
        assert Path(hf_hub_download(rid,f,repo_type=kind,revision=info.oid)).read_bytes()==Path(folder,f).read_bytes()
    print(info.commit_url)
