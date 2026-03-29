# Learn Claude Code - 学习仓库设计文档

## 概述

基于 [Learn Claude Code](https://learn.shareai.run/zh/) 课程创建的学习仓库，通过12个渐进式课程从0到1构建一个 nano Claude Code-like agent。每课只加一个机制，代码从84行增长到694行。

课程哲学："the model is the agent; the code is the harness."

## 仓库结构

按课时文件夹隔离，每课自包含可独立运行：

```
learn-claude-code/
├── README.md                    # 项目介绍（中文）
├── PROGRESS.md                  # 学习进度 checklist（GitHub checkbox）
├── .env.example                 # 环境变量模板
├── .gitignore
├── requirements.txt             # anthropic, python-dotenv
│
├── s01-agent-loop/
│   ├── agent.py                 # 84 LOC - while 循环 + bash 工具
│   └── notes.md                 # 学习笔记（中文）
├── s02-tools/
│   ├── agent.py                 # ~120 LOC - dispatch map + safe_path
│   └── notes.md
├── s03-todo-write/
│   ├── agent.py                 # ~176 LOC - TodoManager + nag reminder
│   └── notes.md
├── s04-subagents/
│   ├── agent.py                 # ~151 LOC - run_subagent() 上下文隔离
│   └── notes.md
├── s05-skills/
│   ├── agent.py                 # ~187 LOC - 两层技能注入
│   ├── skills/                  # SKILL.md 技能文件目录
│   │   └── example/SKILL.md
│   └── notes.md
├── s06-compact/
│   ├── agent.py                 # ~205 LOC - 三层上下文压缩
│   └── notes.md
├── s07-tasks/
│   ├── agent.py                 # ~207 LOC - 文件持久化任务 DAG
│   └── notes.md
├── s08-background/
│   ├── agent.py                 # ~198 LOC - BackgroundManager + 线程
│   └── notes.md
├── s09-teams/
│   ├── agent.py                 # ~348 LOC - MessageBus + TeammateManager
│   └── notes.md
├── s10-protocols/
│   ├── agent.py                 # ~419 LOC - request-response 协议
│   └── notes.md
├── s11-autonomous/
│   ├── agent.py                 # ~499 LOC - 自主扫描 + 认领任务
│   └── notes.md
└── s12-worktree/
    ├── agent.py                 # ~694 LOC - git worktree 隔离
    └── notes.md
```

## 设计决策

### 文件夹隔离 vs 扁平文件 vs 共享库

选择**文件夹隔离**，因为课程核心价值是渐进式增量，`diff s01/agent.py s02/agent.py` 可直接看到每课新增了什么。共享库会破坏这种增量对比的学习体验。

### 自包含运行

每个 `agent.py` 完全自包含，可以 `cd s01-agent-loop && python agent.py` 直接运行。`.env` 放在仓库根目录，各 agent.py 通过 `load_dotenv(Path(__file__).parent.parent / ".env")` 向上查找。

### LLM Provider

使用兼容 API 代理模式，通过 `ANTHROPIC_BASE_URL` 环境变量配置代理端点。`ANTHROPIC_API_KEY` 可选（代理可能自行处理认证）。`MODEL_ID` 外置方便切换模型。

### 语言策略

- 代码注释：英文（与原课程风格一致）
- 学习笔记（notes.md）：中文
- README / PROGRESS.md：中文

### 运行时产物

各课程运行时产物（`.tasks/`、`.team/`、`.transcripts/`、`.worktrees/`、`*.jsonl`）在各自文件夹内自动创建，`.gitignore` 统一排除。

## 进度追踪

`PROGRESS.md` 使用 GitHub 原生 checkbox，按课程的**架构层**分组：

- **工具与执行层**：S01、S02
- **规划与协调层**：S03、S04、S05、S07
- **记忆管理层**：S06
- **并发处理层**：S08
- **协作与扩展层**：S09、S10、S11、S12

按架构层而非纯序号分组，帮助建立心智模型。

## 笔记模板

每课 `notes.md` 固定结构：

1. **核心机制** — 这课引入了什么新机制
2. **关键代码** — 最重要的代码片段及理解
3. **相比上一课的变化** — diff 了什么、为什么加这个
4. **疑问与思考** — 不理解的地方、改进思路

重点记录**增量变化**和**个人思考**。

## 12课内容概要

| 课时 | 主题 | 核心机制 | LOC |
|------|------|----------|-----|
| S01 | Agent Loop | while 循环 + stop_reason 退出条件 | 84 |
| S02 | Tools | TOOL_HANDLERS dispatch map + safe_path 沙箱 | ~120 |
| S03 | TodoWrite | TodoManager 状态机 + nag reminder 注入 | ~176 |
| S04 | Subagents | run_subagent() 独立 messages=[] 上下文隔离 | ~151 |
| S05 | Skills | 两层注入：系统提示摘要 + tool_result 完整内容 | ~187 |
| S06 | Compact | 三层压缩：micro(每轮) + auto(阈值) + manual(手动) | ~205 |
| S07 | Tasks | 文件持久化任务 DAG，blockedBy/blocks 依赖链 | ~207 |
| S08 | Background | BackgroundManager 守护线程 + 通知队列 | ~198 |
| S09 | Teams | MessageBus 邮箱 + TeammateManager 持久队友 | ~348 |
| S10 | Protocols | request_id 关联的 request-response 协议 | ~419 |
| S11 | Autonomous | WORK/IDLE 双阶段 + scan_unclaimed_tasks 自主认领 | ~499 |
| S12 | Worktree | EventBus + WorktreeManager git worktree 隔离 | ~694 |

## 依赖

```
anthropic
python-dotenv
```

无测试框架依赖。手动运行各课程 agent 验证理解。
