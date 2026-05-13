# lobster_mcp/server.py
# D2988 · MCP服务器框架（零内部依赖）

from abc import ABC, abstractmethod
from typing import Any


class ToolHandler(ABC):
    """MCP工具抽象接口"""
    
    @property
    @abstractmethod
    def name(self) -> str:
        """工具名称"""
        ...
    
    @property
    @abstractmethod
    def description(self) -> str:
        """工具描述"""
        ...
    
    @abstractmethod
    def run(self, args: dict[str, Any]) -> str:
        """执行工具"""
        ...


class LobsterMCP:
    """lobster-mcp服务器"""
    
    def __init__(self):
        self._tools: dict[str, ToolHandler] = {}
        print("[lobster-mcp] 服务器初始化")
    
    def register(self, handler: ToolHandler) -> "LobsterMCP":
        """注册工具"""
        assert isinstance(handler, ToolHandler), "handler must be ToolHandler"
        assert handler.name, "tool name must be non-empty"
        self._tools[handler.name] = handler
        print(f"[lobster-mcp] 注册工具: {handler.name}")
        return self
    
    def list_tools(self) -> list[dict]:
        """列出所有工具"""
        return [
            {"name": t.name, "description": t.description}
            for t in self._tools.values()
        ]
    
    def run(self, tool_name: str, args: dict[str, Any]) -> str:
        """执行工具"""
        assert tool_name in self._tools, f"Unknown tool: {tool_name}"
        handler = self._tools[tool_name]
        return handler.run(args)
