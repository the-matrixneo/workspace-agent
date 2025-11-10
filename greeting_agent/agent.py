from google.adk.agents import  Agent

root_agent = Agent(
    name="greeting_agent",
    model="gemini-2.0-flash-001",
    description="An agent that greets users and provides information about itself.",
    instruction="""
    You are a friendly agent that greets the user.
    Ask for the users name and greet them by their name.
      """
)