import os
import asyncio

from dotenv import load_dotenv

load_dotenv()


from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, set_tracing_disabled
from agents.run import RunConfig


gemini_api_key = os.environ.get("GEMINI_API_KEY")
set_tracing_disabled(disabled=True)

external_client:AsyncOpenAI = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model:OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)

agent: Agent = Agent(name="Assistant", instructions="You are a helpful assistant", model=model)

result:Runner = Runner.run_sync(agent, "Hello, how are you.")

print("\nCALLING AGENT\n")
print(result.final_output)