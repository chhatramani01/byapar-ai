"""Exercise connector behavior without uploading or requiring credentials."""
import sys, unittest
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from hf_connector import publish, ROOT

class Hub:
    owner = 'chhatramani'
    def __init__(self):
        self.files, self.commits = {}, []
    def whoami(self):
        return {'name': self.owner}
    def create_repo(self, **args):
        self.files.setdefault(args['repo_id'], {})
    def repo_info(self,repo_id,**kw):
        return SimpleNamespace(private=False,id=repo_id,sha='a'*40)
    def list_repo_files(self,repo_id,**kw):
        return list(self.files[repo_id])
    def hf_hub_download(self,repo_id,filename,**kw):
        return self.files[repo_id][filename]
    def create_commit(self,repo_id,operations,**kw):
        self.commits.append(repo_id)
        for op in operations:
            self.files[repo_id][op.path_in_repo] = op.path_or_fileobj
        return SimpleNamespace(oid='b'*40)

class Tests(unittest.TestCase):
    def test_repeat(self):
        hub=Hub()
        publish(hub)
        publish(hub)
        self.assertEqual(len(hub.commits),2)
        self.assertEqual(sum(map(len,hub.files.values())),9)
    def test_identity(self):
        hub=Hub()
        hub.owner='wrong'
        with self.assertRaises(PermissionError):
            publish(hub)
        self.assertFalse(hub.files)
    def test_conflict(self):
        hub=Hub()
        hub.files['chhatramani/byapar-ai']={'model.onnx':ROOT/'LICENSE'}
        with self.assertRaises(RuntimeError):
            publish(hub)
        self.assertFalse(hub.commits)
if __name__=='__main__':
    unittest.main()
