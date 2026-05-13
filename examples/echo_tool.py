# examples/echo_tool.py
# D2990 · 带参数的示例工具

from lobster_mcp import LobsterMCP, ToolHandler

class EchoTool(ToolHandler):
    name = "echo"
    description = "Echo back input"
    def run(self, args):
        return f"Echo: {args.get('message', '')}"

LobsterMCP().register(EchoTool()).run("echo", {"message": "Hello lobster!"})
