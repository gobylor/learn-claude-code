# Learn Claude Code

从 0 到 1 构建 nano Claude Code-like agent，每次只加一个机制。

基于课程：https://learn.shareai.run/zh/

## 理念

> "The model is the agent; the code is the harness."

## 课程结构

| 课时 | 主题 | 核心机制 | LOC |
|------|------|----------|-----|
| S01 | Agent Loop | while 循环 + stop_reason 退出条件 | 84 |
| S02 | Tools | TOOL_HANDLERS dispatch map + safe_path 沙箱 | ~120 |
| S03 | TodoWrite | TodoManager 状态机 + nag reminder | ~176 |
| S04 | Subagents | run_subagent() 独立 messages=[] | ~151 |
| S05 | Skills | 两层注入：系统提示摘要 + tool_result 全文 | ~187 |
| S06 | Compact | 三层压缩：micro + auto + manual | ~205 |
| S07 | Tasks | 文件持久化任务 DAG，blockedBy/blocks | ~207 |
| S08 | Background | BackgroundManager 守护线程 + 通知队列 | ~198 |
| S09 | Teams | MessageBus 邮箱 + TeammateManager | ~348 |
| S10 | Protocols | request_id 关联的 request-response | ~419 |
| S11 | Autonomous | WORK/IDLE 双阶段 + 自主认领 | ~499 |
| S12 | Worktree | EventBus + WorktreeManager 隔离 | ~694 |

## 快速开始

1. 复制环境变量配置：
   ```bash
   cp .env.example .env
   # 编辑 .env 填入你的 API 代理地址和模型 ID
   ```

2. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

3. 运行任意课时：
   ```bash
   cd s01-agent-loop
   python agent.py
   ```

## 学习方式

每个课时文件夹包含：
- `agent.py` — 你自己实现的代码（跟着课程写）
- `notes.md` — 学习笔记（用自己的话总结）

学习进度见 [PROGRESS.md](PROGRESS.md)。
