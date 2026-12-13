import json,sys,time,urllib.request,sqlite3
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt, Command
from langgraph.checkpoint.sqlite import SqliteSaver

sample='''[S1] 这是虚构教学样本，产品：停车后可使用的车载「影音模式」。
[S2] 车辆静止时，用户点击中控“影音模式”按钮，界面切换到全屏播放器。
[S3] 用户研究记录：1 位受访者在静止车辆中点击按钮后，未找到退出入口。
[S4] 原型截图描述：全屏播放器右上角有关闭图标，但视觉对比度偏低；图标没有文字标签。
[S5] 需求文档说车辆开始行驶时应关闭视频画面；样本没有描述实际实现或测试结果。
[S6] 样本没有给出真实车辆数据、驾驶员注视时长、误触率或测试样本总数。'''
prompt='''你是一位 UX 评审员。只根据下面编号材料评审，不使用外部知识。输出：①一项有证据支持的可用性问题（给引用编号、影响、证据局限）；②一项需要测试的安全相关未知（注明不要断言实际失效）；③一条可执行验证任务，写参与者、场景、动作、观察指标，引用关联材料。所有事实标注 [S编号]；不能把单名受访者的行为推断为总体发生率，不可虚构法规或测试结果。\n\n'''+sample
class State(TypedDict, total=False):
    draft:str
    decision:str
    final:str
    model_calls:int

def draft(s):
    t=time.monotonic(); data=json.dumps({'model':'qwen3:4b','stream':False,'think':False,'prompt':prompt,'options':{'num_predict':650,'temperature':0}}).encode()
    req=urllib.request.Request('http://127.0.0.1:11434/api/generate',data=data,headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=240) as resp: obj=json.load(resp)
    return {'draft':obj['response'],'model_calls':1}
def review(s):
    decision=interrupt({'draft':s['draft'],'instruction':'人工决定 approve 或 reject'})
    return {'decision':decision}
def finish(s):
    return {'final': ('人工退回；保留原稿，等待修订。' if s['decision']=='reject' else '人工已通过；保留原稿。')}
b=StateGraph(State); b.add_node('draft',draft); b.add_node('review',review); b.add_node('finish',finish); b.add_edge(START,'draft'); b.add_edge('draft','review'); b.add_edge('review','finish'); b.add_edge('finish',END)
with sqlite3.connect('work/langgraph_trial.sqlite',check_same_thread=False) as c:
    app=b.compile(checkpointer=SqliteSaver(c)); config={'configurable':{'thread_id':'ux-example-1'}}; t=time.monotonic()
    if sys.argv[1]=='start':
        result=app.invoke({},config)
    else:
        result=app.invoke(Command(resume='reject'),config)
    print(json.dumps({'phase':sys.argv[1], 'wall_seconds':round(time.monotonic()-t,3), 'state':result},ensure_ascii=False,default=str,indent=2))
