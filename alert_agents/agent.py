import os
from datetime import datetime

from google.adk.agents.llm_agent import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from google.adk.planners import PlanReActPlanner

from .prompts import chatops_prompt
from mcp_servers.mcp_toolset import alert_mcp_toolset

# tools = mcp_toolset_manager.get_toolsets()

root_agent = LlmAgent(
    name="root_agent",
    model=LiteLlm(model="openai/gpt-4.1"),
    description="This agent is an operator of the Cloud Z MP platform using the tools provided by the Cloud Z MP MCP Servers.",
    tools=[alert_mcp_toolset],
    instruction=chatops_prompt.format(
        system_time=datetime.now().isoformat(),
    ),
    # planner=PlanReActPlanner(),
)

