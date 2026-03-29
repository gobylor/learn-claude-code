# S01 - Agent Loop

## 核心机制
<!-- 这课引入了什么新机制？用自己的话总结 -->

## 关键代码
<!-- 最重要的代码片段及理解 -->

### ANTHROPIC_BASE_URL 代理兼容性处理 (agent.py:24-25)

```python
if os.getenv("ANTHROPIC_BASE_URL"):
    os.environ.pop("ANTHROPIC_AUTH_TOKEN", None)
```

Anthropic SDK 有两个认证变量：`ANTHROPIC_API_KEY`（标准密钥）和 `ANTHROPIC_AUTH_TOKEN`（OAuth 令牌，优先级更高）。

当使用第三方中转服务（通过 `ANTHROPIC_BASE_URL` 指定）时，中转服务通常只认 `ANTHROPIC_API_KEY`。如果 `ANTHROPIC_AUTH_TOKEN` 同时存在（如 Claude Code 的 OAuth 登录凭证），SDK 会优先用它认证，但中转服务不认，请求会失败。

因此：用代理时清掉 OAuth token，确保 SDK 走 API Key 认证。

## 从零开始的设计决策
<!-- 为什么选择 while 循环？为什么用 stop_reason 做退出条件？ -->

## Anthropic Messages API 数据模型

### Request — `client.messages.create()`

```python
response = client.messages.create(
    model="claude-opus-4-6",  # 必填 - 模型 ID
    max_tokens=8000,          # 必填 - 最大输出 token 数（设太小会截断）
    messages=[...],           # 必填 - 对话历史，user/assistant 必须交替，首条必须 user
    system="...",             # 可选 - 系统提示词
    tools=[...],              # 可选 - 工具定义列表
)
```

messages 中的三种消息角色：
```python
{"role": "user", "content": "Hello"}                          # 用户输入
{"role": "assistant", "content": response.content}             # 助手回复（原样回传）
{"role": "user", "content": [{"type": "tool_result", ...}]}   # 工具结果（user 角色包装）
```

### Response — `Message` 对象

```python
Message(
    id='msg_01XFD...',
    content=[TextBlock(...), ToolUseBlock(...)],  # 内容块列表
    stop_reason='end_turn',                       # 停止原因 ← agent loop 的关键
    usage=Usage(input_tokens=150, output_tokens=42),
)
```

**stop_reason** — Agent Loop 的核心控制信号：

| 值 | 含义 | Loop 行为 |
|----|------|-----------|
| `"end_turn"` | 自然结束 | **退出循环** |
| `"tool_use"` | 想调工具 | **继续循环** — 执行工具，反馈结果 |
| `"max_tokens"` | 达到上限 | 输出被截断 |

**content** — 实际输出结构（真实运行结果）：

```python
# Case 1: stop_reason="end_turn" — 纯文本回复
content = [
    TextBlock(citations=None, text='Hello, dear friend.', type='text')
]

# Case 2: stop_reason="tool_use" — 工具调用（通常先说话再调工具）
content = [
    TextBlock(citations=None, text="I'll run the echo command for you.", type='text'),
    ToolUseBlock(id='call_00_qisl...', input={'command': 'echo hello'}, name='bash', type='tool_use')
]
# ToolUseBlock.id 必须在 tool_result 中回传以匹配
```

### Agent Loop 流程图

```mermaid
flowchart TD
    A[用户输入] --> B["messages.create(model, system, messages, tools, max_tokens)"]
    B --> C{stop_reason?}
    C -->|"end_turn"| D[返回文本回复 — 循环结束]
    C -->|"tool_use"| E[从 content 提取 ToolUseBlock]
    E --> F[执行工具函数]
    F --> G["收集 tool_result（回传 tool_use_id）"]
    G --> H["追加到 messages：\n1. assistant turn（response.content）\n2. user turn（[tool_result, ...]）"]
    H --> B
```

## 疑问与思考
<!-- 不理解的地方、自己的想法、改进思路 -->
