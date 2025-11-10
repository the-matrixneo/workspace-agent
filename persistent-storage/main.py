import asyncio 
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import DatabaseSessionService
from memory_agent.agent import memory_agent
from utils import call_agent_async

load_dotenv()
#persistent session service
db_url=""
session_service = DatabaseSessionService(db_url=db_url)