# examples/hello_tool.py
# D2990 · 5行注册示例（核心卖点）
# 运行方式: cd lobster-mcp && python -c "import sys; sys.path.insert(0,'.'); exec(open('examples/hello_tool.py').read())"

import sys
sys.path.insert(0, "d:/mingjue/lobster-mcp")
from lobster_mcp import LobsterMCP, ToolHandler

class HelloTool(ToolHandler):
    name = "hello"
    description = "Say hello"
    def run(self, args):
        name = args.get("name", "world")
        return f"Hello, {name}!"

if __name__ == "__main__":
    result = LobsterMCP().register(HelloTool()).run("hello", {"name": "Mingjue"})
    print(result)
