from datetime import datetime

from google.adk.agents.llm_agent import LlmAgent
from google.adk.agents.parallel_agent import ParallelAgent
from google.adk.agents.sequential_agent import SequentialAgent
from google.adk.models.lite_llm import LiteLlm
from .prompts import (
    alert_receiver_prompt,
    final_report_prompt,
    kubernetes_manager_prompt,
    log_collector_prompt,
    metric_collector_prompt,
)

from mcp_servers.mcp_toolset import (
    alert_mcp_toolset,
    log_mcp_toolset,
    mcm_mcp_toolset,
    metric_mcp_toolset,
)

alert_receiver_agent = LlmAgent(
    name="alert_receiver_agent",
    model=LiteLlm(model="openai/gpt-4.1"),
    description="This agent is an operator for the alert receiver",
    tools=[alert_mcp_toolset],
    instruction=alert_receiver_prompt.format(
        system_time=datetime.now().isoformat(),
    ),
    output_key="alert_info",
)

kubernetes_manager_agent = LlmAgent(
    name="kubernetes_manager_agent",
    model=LiteLlm(model="openai/gpt-4.1"),
    description="This agent is an operator for the kubernetes management",
    tools=[mcm_mcp_toolset],
    instruction=kubernetes_manager_prompt,
    output_key="kubernetes_manager_result",
)

metric_collector_agent = LlmAgent(
    name="metric_collector_agent",
    model=LiteLlm(model="openai/gpt-4.1"),
    description="This agent is an operator for the metric collector",
    tools=[metric_mcp_toolset],
    instruction=metric_collector_prompt,
    output_key="metric_collector_result",
)

log_collector_agent = LlmAgent(
    name="log_collector_agent",
    model=LiteLlm(model="openai/gpt-4.1"),
    description="This agent is an operator for the log collector",
    tools=[log_mcp_toolset],
    instruction=log_collector_prompt,
    output_key="log_collector_result",
)

analyzer_agent = ParallelAgent(
    name="analyzer_agent",
    description="This agent is an operator for the analyzer",
    sub_agents=[
        kubernetes_manager_agent,
        metric_collector_agent,
        log_collector_agent,
    ],
)

final_report_agent = LlmAgent(
    name="final_report_agent",
    model=LiteLlm(model="openai/gpt-4.1"),
    description="This agent is an operator for the final report",
    instruction=final_report_prompt,
)

root_agent = SequentialAgent(
    name="root_agent",
    description="This agent is an operator for the alert triage",
    sub_agents=[
        alert_receiver_agent,
        # kubernetes_manager_agent,
        # metric_collector_agent,
        # log_collector_agent,
        analyzer_agent,
        final_report_agent,
    ],
)