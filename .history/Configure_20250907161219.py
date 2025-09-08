from agents import Agent,Runner,OpenAIChatCompletionsModel,set_tracing_disabled
from openai import AsyncOpenAI
from dotenv import load_dotenv
from bilal_fareed_code.HotelBooking import HotelBookAgent
from bilal_fareed_code.HotelInfo import HotelInfo
import asyncio
import os

load_dotenv(override=True)
set_tracing_disabled(disabled=True)
gemini_api = os.getenv("GEMINI_API_KEY")
if not gemini_api:
    raise ValueError("Gemini api is not found")

client = AsyncOpenAI(api_key=gemini_api,base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

Model = OpenAIChatCompletionsModel(model="gemini-2.5-flash",openai_client=client)