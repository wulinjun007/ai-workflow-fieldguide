# 前三项目隔离试跑检查

日期：2026-12-13（北京时间）  
范围：不修改全局安装、不启动 Docker、不下载模型；项目本身尚未运行。  
共同输入计划：同一份脱敏 HMI/UX 案例，以来源、事实、未知、审核项为输出；本轮前三项目均未到模型调用步骤。

| 项目 | 实际检查 | 结果 | 缺口 |
|---|---|---|---|
| Flowise | 在 work 目录运行 `npx --no-install flowise --version` | 退出 1：`npx canceled due to missing packages and no YES option: ["flowise@1.6.0"]` | 未安装可用包；版本号是 npx 本次解析结果，不代表官方最新版本。未打开界面、未接模型或测试 Agentflow。 |
| Langflow | 在 work 目录运行 `uv run --offline --no-project --with langflow langflow --version` | 退出 1：`langflow was not found in the cache`；`pip show langflow` 亦未发现 | 脱机缓存缺包；未启动、未连模型、未验证追踪或恢复。 |
| Dify | 只读运行 `docker compose version` 和 `docker info --format '{{.ServerVersion}}'` | 前者退出 1：`docker: unknown command: docker compose`；后者退出 1：`Cannot connect to the Docker daemon at unix:///Users/mac/.colima/plane/docker.sock` | 当前 Docker 命令无 compose 子命令，daemon 不可连接；按要求没有启动服务，未启动 Dify。 |

已有 Node v22.12.0；Ollama 服务的 `/api/tags` 正常返回，已有 `qwen3:4b`，但上述项目均未实际调用该模型。本轮未请求远程模型凭证，没有多智能体交接、超时恢复、重复执行验证、耗时比较或人工修改记录。npx 额外写了 npm 自身的日志；没有全局安装包。后续可在用户环境允许的隔离目录安装项目依赖并重新执行，但启动 Docker 和任何大安装需单独按任务约束决定。
