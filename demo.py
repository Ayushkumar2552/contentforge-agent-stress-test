"""Offline fixture demonstration: no search or LLM API requests."""
from pathlib import Path
from datetime import datetime
from app import run, ASSETS

class FixtureTools:
    def search(self, query):
        return [{'title':'Fixture A — function calling','href':'https://example.com/fixture-a','body':'A model can request a function; application code executes it and returns the result.'}, {'title':'Fixture B — guardrails','href':'https://example.com/fixture-b','body':'A step limit restricts the number of operations. Human approval can be required before publication.'}]
    def llm(self, role, instruction, payload):
        if role=='planner': return {'queries':['function calling','step limits','human approval'],'angle':'Learn safe tool use'}
        if role=='writer':
            blocks={
                'blog':[('A model can request a function. Application code executes it and returns the result.','S1'),('A step limit restricts the number of operations.','S2'),('Human approval can be required before publication.','S2')],
                'social_1':[('Function calling lets a model request a function and receive its result.','S1')],
                'social_2':[('A step limit restricts agent operations.','S2')],
                'social_3':[('Human approval can be required before publication.','S2'),('Every agent doubles productivity.','S99')],
                'newsletter':[('Application code executes requested functions and returns results.','S1'),('Step limits restrict operations; human approval can precede publication.','S2'),('Guardrails eliminate all errors.','S2')]}
            return {'assets':{k:{'title':k,'blocks':[{'text':t,'sources':[s]} for t,s in rows]} for k,rows in blocks.items()}}
        if role=='reviewer': return {'verdicts':[{'id':b['id'],'supported':'eliminate all errors' not in b['text'],'reason':'Fixture evidence does not establish elimination of errors' if 'eliminate all errors' in b['text'] else 'Matches fixture excerpt'} for b in payload['blocks']]}
        raise ValueError(role)

if __name__=='__main__':
    out=Path(__file__).parent/'demo_runs'/datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    _, catches=run('AI Learning Lab','Safe AI tool use',FixtureTools(),out,mode='OFFLINE FIXTURE — simulated model and search',inject=True)
    for catch in catches: print(catch['id'],catch['reason'],sep=': ')
