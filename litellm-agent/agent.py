import os
import random

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

model=LiteLlm(
    model="openrouter/nvidia/nemotron-nano-12b-v2-vl:free",
    apikey=os.getenv("OPENROUTER_API_KEY"),
)

def get_dad_joke():
    jokes = [
        "why did you went to swim in desert?",
        "I love malai chaap",
        "Chup chaap hehe"
    ]
    return random.choice(jokes)

root_agent = Agent(
    name="dad_joke_agent",
    model=model,
    description="Dad joke agent",
    instruction=
    """
    You are the helpful assistant that can tell dad jokes.Only tool used `get dad jokes`
    """,
    tools=[get_dad_joke],
)