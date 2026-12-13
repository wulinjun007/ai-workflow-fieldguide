import os, json, sqlite3,sys
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.sqlite import SqliteSaver
class State(TypedDict,total=False):
    draft:str
    receipt:str

def prepare(s):
    return {'draft':json.load(open('work/langgraph-resume.json'))['state']['draft']}
def fail_then_resume(s):
    if os.environ.get('SIMULATED_TIMEOUT')=='1': raise TimeoutError('simulated timeout before any external action')
    return {'receipt':'继续执行；不含外部写操作'}
b=StateGraph(State); b.add_node('prepare',prepare);b.add_node('call',fail_then_resume);b.add_edge(START,'prepare');b.add_edge('prepare','call');b.add_edge('call',END)
with sqlite3.connect('work/langgraph_timeout.sqlite',check_same_thread=False) as c:
 app=b.compile(checkpointer=SqliteSaver(c)); config={'configurable':{'thread_id':'timeout-1'}}
 try:
  result=app.invoke({} if sys.argv[1]=='start' else None,config)
  print(json.dumps({'phase':sys.argv[1],'state':result},ensure_ascii=False))
 except TimeoutError as e:
  snap=app.get_state(config)
  print(json.dumps({'phase':sys.argv[1],'error':str(e),'saved_draft_length':len(snap.values.get('draft','')),'next':snap.next},ensure_ascii=False))
