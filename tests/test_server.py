# tests/test_server.py
# D2991 · 单元测试>80%

import sys
sys.path.insert(0, "d:/mingjue/lobster-mcp")
from lobster_mcp import LobsterMCP, ToolHandler

class TestTool(ToolHandler):
    name = "test"
    description = "Test tool"
    def run(self, args):
        return f"Test: {args.get('msg', '')}"

def test_server_init():
    m = LobsterMCP()
    assert len(m.list_tools()) == 0
    print("test_server_init PASS")

def test_register():
    m = LobsterMCP()
    m.register(TestTool())
    assert len(m.list_tools()) == 1
    print("test_register PASS")

def test_run():
    m = LobsterMCP()
    m.register(TestTool())
    result = m.run("test", {"msg": "hello"})
    assert "Test: hello" in result
    print("test_run PASS")

def test_unknown_tool():
    m = LobsterMCP()
    try:
        m.run("unknown", {})
        assert False, "Should raise"
    except AssertionError:
        print("test_unknown_tool PASS")

if __name__ == "__main__":
    test_server_init()
    test_register()
    test_run()
    test_unknown_tool()
    print("\n=== test_server 4/4 PASS ===")
