from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset
from google.adk.tools.mcp_tool.mcp_toolset import StreamableHTTPConnectionParams


alert_mcp_toolset = MCPToolset(
    connection_params=StreamableHTTPConnectionParams(
        url="http://zmp-alert-openapi-mcp-server.aiops:20000/mcp",
        headers={"Accept": "text/event-stream"},
    ),
    tool_filter=[],
)

mcm_mcp_toolset = MCPToolset(
    connection_params=StreamableHTTPConnectionParams(
        url="http://zmp-mcm-openapi-mcp-server.aiops:20002/mcp",
        headers={"Accept": "text/event-stream"},
    ),
    tool_filter=[],
)

metric_mcp_toolset = MCPToolset(
    connection_params=StreamableHTTPConnectionParams(
        url="http://zmp-mcm-openapi-mcp-server.aiops:20002/mcp",
        headers={"Accept": "text/event-stream"},
    ),
    tool_filter=[],
)

log_mcp_toolset = MCPToolset(
    connection_params=StreamableHTTPConnectionParams(
        url="http://zmp-logging-openapi-mcp-server.aiops:20004/mcp",
        headers={"Accept": "text/event-stream"},
    ),
    tool_filter=[],
)