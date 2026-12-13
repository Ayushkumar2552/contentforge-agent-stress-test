import tempfile
import unittest
import json
from pathlib import Path
from app import run, ASSETS, ToolLog, review
from demo import FixtureTools

class Tests(unittest.TestCase):
    def test_full_pipeline(self):
        with tempfile.TemporaryDirectory() as temp:
            out=Path(temp)/'run'
            final,catches=run('Brand','AI tool use',FixtureTools(),out,mode='OFFLINE',inject=True)
            self.assertEqual(set(final),set(ASSETS))
            self.assertEqual(len(catches),3)
            self.assertNotIn('100% accuracy',(out/'content_pack.md').read_text())
            self.assertNotIn('eliminate all errors',(out/'content_pack.md').read_text())
            events=[json.loads(line) for line in (out/'tool_calls.jsonl').read_text().splitlines()]
            self.assertEqual(len(events),7)
            self.assertEqual([e['call_id'] for e in events],list(range(1,8)))
    def test_writer_retry(self):
        class Retry(FixtureTools):
            attempts=0
            def llm(self,role,instruction,payload):
                if role=='writer':
                    self.attempts+=1
                    if self.attempts==1: return {'assets':{'blog':{}}}
                return super().llm(role,instruction,payload)
        with tempfile.TemporaryDirectory() as temp:
            out=Path(temp)/'run'
            final,_=run('Brand','AI tool use',Retry(),out)
            self.assertEqual(set(final),set(ASSETS))
            self.assertTrue((out/'writer_attempt_1.json').exists())
    def test_failed_tool_logged(self):
        with tempfile.TemporaryDirectory() as temp:
            log=ToolLog(Path(temp)/'log')
            with self.assertRaises(ZeroDivisionError): log.call('test',{},lambda:1/0)
            self.assertEqual(json.loads(log.path.read_text())['status'],'failed')
    def test_missing_review_blocks_release(self):
        class Bad(FixtureTools):
            def llm(self,role,instruction,payload):
                if role=='reviewer': return {'verdicts':[]}
                return super().llm(role,instruction,payload)
        with tempfile.TemporaryDirectory() as temp:
            out=Path(temp)/'run'
            with self.assertRaises(ValueError): run('Brand','AI tool use',Bad(),out)
            self.assertFalse((out/'content_pack.md').exists())
    def test_no_evidence_blocks(self):
        class Bad(FixtureTools):
            def search(self,query): return []
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(RuntimeError): run('Brand','AI tool use',Bad(),Path(temp)/'run')
    def test_tool_limit(self):
        with tempfile.TemporaryDirectory() as temp:
            log=ToolLog(Path(temp)/'log')
            for _ in range(15): log.call('test',{},lambda:None)
            with self.assertRaises(RuntimeError): log.call('test',{},lambda:None)
if __name__=='__main__': unittest.main()
