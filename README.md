# lobster-mcp

5行代码把任何Python函数变成MCP工具。

## 安装

```bash
pip install lobster-mcp
```

## 5行示例

```python
from lobster_mcp import LobsterMCP, ToolHandler

class HelloTool(ToolHandler):
    name = "hello"
    description = "Say hello"
    def run(self, args):
        return f"Hello, {args.get('name', 'world')}!"

LobsterMCP().register(HelloTool()).run("hello", {"name": "Mingjue"})
```

## 更多示例

- `examples/hello_tool.py` - 最简示例
- `examples/echo_tool.py` - 带参数示例

## 开发

```bash
pip install -e ".[dev]"
pytest --cov=lobster_mcp
```

## 贡献

欢迎提交PR！
