# S02 - Tools

## 核心机制
<!-- dispatch map 如何工作？safe_path 解决什么问题？ -->
### what

tool handlers =  tools 加了一层管理层
> All problems in computer science can be solved by another level of indirection


### why
其实我也不懂，bash 能实现的读写编辑文件，为什么新增 tools 来处理  
但是引入 tools handlers 后，可以增加更多 tools 的支持。

### how
```mermaid
flowchart TD
    Start(("Start"))
    CallLLM["Call LLM"]
    StopReason{"stop reason?"}
    ToolHandlers["tool handlers"]
    ToolExecute["tool execute"]
    AppendResult["append result"]
    End(("End"))

    Start --> CallLLM
    CallLLM --> StopReason
    StopReason -- "tool_use" --> ToolHandlers
    ToolHandlers --> ToolExecute
    ToolExecute --> AppendResult
    AppendResult --> CallLLM
    StopReason -- "stop" --> End
```


## 关键代码
<!-- TOOL_HANDLERS 字典、safe_path 函数 -->
tool handlers

## 相比上一课的变化
<!-- diff s01 vs s02：循环不变，新增了什么？ -->
新增 tools handlers 额外支持了其他的 tools

## 疑问与思考
