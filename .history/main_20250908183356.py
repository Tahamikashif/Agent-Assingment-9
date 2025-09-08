from Configure import Agent,Model,Runner,asyncio
from bilal_fareed_code.Fareed.HotelBooking import HotelBookAgent
from bilal_fareed_code.Bilal.HotelInfo import HotelInfo
from agents import SQLiteSession




session = SQLiteSession(session_id="Conversation_123",db_path="my_sess.sqlite")

TriageAgent:Agent = Agent(name="Assistant",instructions=""" 
        You are helful Assistant
            -You check user query how to related from HotelBookAgent or HotelInfo can handoff.
                     
                     """
                     
                     ,model=Model,handoffs=[HotelBookAgent,HotelInfo])



async def main():
    while True:
     msg = input("Enter Your Sentences ")
     result = await Runner.run(starting_agent=TriageAgent,input=msg,session=session)
     print(result.final_output)

     if msg == "exit":
         break

if __name__ == "__main__":
    asyncio.run(main())
