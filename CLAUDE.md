# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a multi-agent AI system built on Google ADK (Agent Development Kit) for managing and analyzing Cloud Z MP platform operations. The project contains two main agent implementations:

1. **simple_agent**: Basic LLM agent with minimal configuration
2. **alert_agents**: Production-grade multi-agent system for Kubernetes alert monitoring and analysis

## Core Architecture

### Agent Framework (Google ADK)

The project uses Google ADK with the following key components:
- **LlmAgent**: Base agent class with LLM model, tools, and planners
- **MCPToolset**: Model Context Protocol toolsets for external service integration
- **PlanReActPlanner**: Reasoning and action planning for agent behavior
- **LiteLlm**: Model abstraction layer supporting multiple LLM providers

### MCP Toolset Manager Pattern

The `MCPToolsetManager` class (`alert_agents/mcp_toolset_manager.py`) is the central integration point for external services:
- Supports three transport types: `sse`, `streamable_http`, `stdio`
- Configuration-driven toolset registration via `add_toolset_from_config()`
- Currently integrates with 4 Cloud Z MP MCP servers:
  - Alert server (port 20000)
  - CI/CD server (port 20001)
  - MCM server (port 20002)
  - Logging server (port 20004)

### Agent Architecture - Alert System

The alert_agents system follows a hierarchical multi-agent pattern:

1. **root_agent**: ChatOps operator receiving user queries in Korean
2. **Specialized sub-agents** (defined in prompts.py):
   - `alert_receiver_prompt`: Receives and summarizes alert information
   - `log_collector_prompt`: Collects Kubernetes resource logs
   - `kubernetes_manager_prompt`: Queries K8s resource status and events
   - `metric_collector_prompt`: Retrieves time-series metrics data
   - `final_report_prompt`: Synthesizes analysis results into actionable reports

Each prompt template extracts Kubernetes resource information from alert metadata (realm, cluster, namespace, resource_type, resource_name) and queries corresponding MCP servers.

## Development Commands

### Environment Setup
```bash
# Install dependencies with uv (Python 3.12+ required)
uv sync

# Activate virtual environment
source .venv/bin/activate
```

### Running Agents
```bash
# Run simple agent
python -m simple_agent.agent

# Run alert agent system (local dev mode - no MCP servers)
adk run alert_agents

# Run alert agent with MCP servers (requires Cloud Z MP infrastructure)
LOCAL_DEV_MODE=false adk run alert_agents

# Test MCP toolset manager
python -m alert_agents.mcp_toolset_manager
```

## Key Design Patterns

### 1. Prompt Engineering with Format Strings
All prompts in `prompts.py` use `.format()` for runtime variable injection:
- `{system_time}`: ISO 8601 timestamp for temporal context
- `{alert_info}`: Alert metadata for specialized agents
- `{kubernetes_manager_result}`, `{log_collector_result}`, etc.: Sub-agent results for synthesis

### 2. Multi-Transport MCP Integration
The `MCPToolsetManager` abstracts transport complexity:
- Production uses `streamable_http` for HTTP/2 streaming
- Development can use `stdio` for local process communication
- `sse` (Server-Sent Events) for event-driven architectures

### 3. Korean Language Output
The alert system outputs exclusively in Korean (`Your response should be in Korean`). All prompts specify:
- Markdown table formatting for data presentation
- ISO 8601 date/time format with UTC timezone
- Field-level detail in tables (not summaries)

### 4. Model Flexibility
Agents use `LiteLlm` wrapper for model swapping:
```python
model=LiteLlm(model="openai/gpt-4.1")  # Can swap to Gemini, Claude, etc.
```

## Important Considerations

### MCP Server Dependencies & Local Development

The alert_agents system has two modes:

**Local Development Mode (default)**:
- Set `LOCAL_DEV_MODE=true` (default if not set)
- Agent runs without MCP server connections
- Suitable for testing agent logic, prompt engineering, and basic functionality
- No access to Cloud Z MP tools (alerts, logs, metrics, K8s resources)

**Production Mode**:
- Set `LOCAL_DEV_MODE=false`
- Requires Cloud Z MP infrastructure to be running
- All MCP server URLs point to internal Kubernetes services (`*.aiops:200XX`)
- Connection failures will occur outside the Cloud Z MP cluster environment
- MCP servers configured in `mcp_toolset_manager.py:116-135`:
  - alert-mcp-server (port 20000)
  - cicd-mcp-server (port 20001)
  - mcm-mcp-server (port 20002)
  - log-mcp-server (port 20004)

### Kubernetes Resource Extraction
The prompts assume alert metadata contains structured K8s resource information:
- `realm`: Multi-cluster environment identifier
- `cluster`: Kubernetes cluster name
- `namespace`: K8s namespace
- `resource_type`: pod, node, service, deployment, etc.
- `resource_name`: Specific resource identifier

Ensure alerts from Cloud Z MP follow this schema for proper extraction.

### Date/Time Handling
All timestamps MUST be ISO 8601 format with UTC timezone:
- Format: `YYYY-MM-DDTHH:mm:ss.sss+00:00`
- KST conversion only in metric trend charts: `%Y-%m-%dT%H:%M:%S%z` with `+09:00`

### Agent Response Structure
The final report follows a strict markdown structure:
1. Alert Information (table)
2. Issue Diagnostics (sub-sections: K8s Status, Events, Logs, Metrics)
3. Action Plan (including kubectl commands when applicable)
4. Conclusion

Do not deviate from this structure when modifying `final_report_prompt`.

## Extending the System

### Adding New MCP Servers
```python
# In mcp_toolset_manager.py config
"new-server": {
    "transport": "streamable_http",
    "url": "http://new-service.aiops:PORT/mcp",
}
```

### Creating New Specialized Agents
1. Define prompt in `prompts.py` with clear role and output format
2. Add agent instantiation with the prompt in `agent.py`
3. Ensure prompt uses `.format()` for runtime variable injection
4. Follow Korean output requirement if targeting Cloud Z MP operators
