from google.adk.agents.llm_agent import LlmAgent
from google.adk.tools import google_search
from google.adk.planners import PlanReActPlanner
from google.adk.models.lite_llm import LiteLlm

root_agent = LlmAgent(
    # model='gemini-2.5-flash',
    model=LiteLlm(model="openai/gpt-4.1"),
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    # tools=[google_search],
    planner=PlanReActPlanner(),
)
