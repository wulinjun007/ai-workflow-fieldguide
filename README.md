# AI 工作流研究网站

静态中文网站，涵盖任务拆解、专家研究、可交互流程机制示意、试验、思维模型、风险与一手资料。

在该目录运行：

```bash
python3 -m http.server 8000
```

浏览器打开 http://localhost:8000 。使用 HTTP 是为了让浏览器能读取 `data.json`。关闭服务使用 Control-C。静态部署时不需要构建工具。

## 数据

`data.json` 保存核验后的仓库数据。`projects` 是数组，字段：`rank`、`name`、`url`、`status`、`summary`、`version`、`scores`（`business`、`local_remote`、`recovery`、`maintenance`，分别按 40/30/20/10 权重换算）、`evidence_url`、`diagram`（标注为机制示意）、`command`（应包含输入、动作、通过条件）。当前空数组表示未加载经核验的数据，不代表没有项目。

流程演示是预设机制示意，按钮不会调用模型、修改文件、发送请求或运行智能体。复制按钮只在用户主动点击后访问剪贴板。除浏览器打开外链外，站点无服务端、分析或账号功能。
