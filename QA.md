# 任务约定和验证记录

日期：2026-12-13（北京时间）。用途：帮助用户理解 AI 工作流的价值、候选机制与可验证性；网站为研究与交互示意，不是连接模型的产品。已有 AgentStack 50、AI UX Atlas 与 Game UX/HMI Atlas 仅作为参考，本次不覆盖。

## 口径与对标

- GitHub 原榜：`agent workflow in:description`，按 stars 降序，前 20，[原榜](https://github.com/search?q=agent+workflow+in%3Adescription&type=repositories&s=stars&o=desc)；原始数据见 [github-top20-raw.json](github-top20-raw.json)。Star 是关注度而非质量。
- 从候选深读 Flowise Agentflow V2、Langflow Ollama、LangGraph interrupt、n8n 执行记录和 AnythingLLM 模型配置；来源与每项目初步分数在 [projects-evidence.json](projects-evidence.json)。候选列表经业务相关性补充，与高星原榜不是同一份排名。
- 目标权重 40/30/20/10：依业务适配、本地与远程协同、追踪恢复、维护许可做研究者探索性估分。信息不完整按保守方式处理，差分不代表精确测量；许可、客户端和推理位置并非全部完成核验。
- 用户希望对话中逐项图解与每项可复制的完整试跑命令。网站有 20 条机制示意及一手文档入口；多数命令仍需手动配置，真实截图未逐个获取，此项**未完成**。

## 要求 → 方法 → 结果

| 要求 | 方法 | 状态与证据 |
| --- | --- | --- |
| 专家额外工作、一手素材、方法、独立可信依据与重写 | 对照用户原文逐项检查 | 文件与页面已覆盖；见 [report.md](report.md)，独立领域专家和真实用户复核未做 |
| 薪酬层级与人物观点 | 查原始访谈与官方评估方法 | 收入与能力不作一一对应；材料中若干断言未证实 |
| 20 个候选、来源、机制与分数 | 搜索仓库、人工查一手文档并记录 | 20 条探索性记录；深度和版本不均，不能称完整的最终排名；20 项均未做端到端验收 |
| 一致样本基线 | 本机 Ollama，虚构样本，qwen3:4b | **未通过**：700 token 截断；详见 [local-baseline.md](local-baseline.md)，耗时受并发干扰 |
| 候选运行、人工退回与恢复 | LangGraph 1.3.3，SQLite checkpointer 3.2.0，真实本地模型输出；另起进程恢复 | 草稿保留、人工退回、状态内调用次数为 1；生成内容不满足样题，不能算质量通过；见 [启动](langgraph-start.json) 与 [恢复](langgraph-resume.json) |
| 超时与重复执行 | 人为在无外部写入节点抛 TimeoutError，进程重启后继续 | 保存了 1026 字符草稿并恢复；仅为注入错误，不是实际网络超时；没有验证外部副作用幂等，见 [超时](langgraph-timeout-start.json) 与 [恢复](langgraph-timeout-resume.json) |
| 前三名、本地与远程、多智能体联合试跑 | 检查可用环境；Docker 服务不可用，远程凭证未核验 | **未完成**；本轮不把安装或文档当实测。前三名均未试跑。 |
| 三个分支可交互 | Chrome 在本地页逐个点击 | 正常/超时/退回各显示 4 步，pressed 状态更新；均为示意，不执行代理 |
| 网站与适配 | Chrome 1440×900、390×844；DOM 和 console 检查 | 20 个项目及 20 个模型渲染；390 宽无水平溢出，控制台无错误；未做真实用户与多浏览器测试 |
| 性能诊断 | Chrome Performance、代码和资源体量 | 一次本地追踪，见 [performance.md](performance.md)；未证明 100 倍 |
| 思维模型与风险 | 对照 20 个原始模型与风险内容 | 网站覆盖 20 个模型和 4 类综合风险；未逐条实施原有 20 项职业建议，旧职业目标待用户确认 |
| GitHub 发布 | 创建独立仓库、Pages、线上读回 | 以最终交付时实际状态为准 |

## LangGraph 试跑复现

在项目目录创建隔离 Python 环境，并确保已有可用的本地 Ollama 和 `qwen3:4b`；操作会消耗本机算力。

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install 'langgraph==1.3.3' 'langgraph-checkpoint-sqlite==3.2.0'
mkdir -p work
python langgraph_trial.py start > work/langgraph-start.json
python langgraph_trial.py resume > work/langgraph-resume.json
SIMULATED_TIMEOUT=1 python langgraph_timeout.py start > work/langgraph-timeout-start.json
python langgraph_timeout.py resume > work/langgraph-timeout-resume.json
```

成功条件：第一步在人工审核暂停并有 `draft`；第二步 `decision=reject` 且 `model_calls=1`；模拟超时后草稿长度大于零，恢复后仍在。脚本只能证明本示例节点行为；重复运行前更换数据库或 thread ID，不能当作外部服务的幂等性证明。包、模型版本或机器不同可产生不同结果。

## 费用与权利

本轮所述本地试验未使用付费远程模型；新增费用 0 元。实际平台 Token 用量未知。本项目来源包含公开链接，发布前应再次检查资料许可；示例为虚构数据，未上传客户原始资料或凭证。
