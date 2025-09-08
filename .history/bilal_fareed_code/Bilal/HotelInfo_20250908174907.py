from agents import Agent,function_tool
from Configure import Model



hotels_data = {
    "karachi": [
        {"name": "Pearl Continental Karachi", "location": "Club Road", "rating": 5,"price":2000,"Available room":10},
        {"name": "Mövenpick Hotel", "location": "Club Road", "rating": 5,"price":3000,"Available room":20},
        {"name": "Marriott Karachi", "location": "Abdullah Haroon Road", "rating": 5,"price":5000,"Available room":30},
        {"name": "Avari Towers", "location": "Fatima Jinnah Road", "rating": 5,"price":6000,"Available room":40},
        {"name": "Regent Plaza", "location": "Shahrah-e-Faisal", "rating": 4,"price":7000,"Available room":50},
        {"name": "Hotel Mehran", "location": "Shahrah-e-Faisal", "rating": 4,"price":9000,"Available room":60},
        {"name": "Beach Luxury Hotel", "location": "M.T. Khan Road", "rating": 4,"price":20000,"Available room":70},
        {"name": "Ambassador Hotel", "location": "Saddar", "rating": 3,"price":22000,"Available room":80},
        {"name": "Hotel Crown Inn", "location": "Shahrah-e-Liaquat", "rating": 3,"price":10000,"Available room":90},
        {"name": "Royal Inn Hotel", "location": "Gulshan-e-Iqbal", "rating": 3,"price":35000,"Available room":120},
    ],
    "dodariya": [
        {"name": "Kolachi", "location": "Do Darya, DHA", "rating": 5,"price":2000,"Available room":140},
        {"name": "Charcoal BBQ n Grill", "location": "Do Darya, DHA", "rating": 5,"price":60000,"Available room":150},
        {"name": "Kababi", "location": "Do Darya, DHA", "rating": 4,"price":70000,"Available room":190},
        {"name": "Al Habib Restaurant", "location": "Do Darya, DHA", "rating": 4,"price":90000,"Available room":200},
    ]
}

@function_tool
def HotelB(query:str):
    "Hotels Informations"
    print("Hohyel Information Tool ....")

    query = query.lower().strip()

    location_map = {
        "karachi": "karachi",
        "do dariya": "dodariya",
        "dodariya": "dodariya"
    }

    # # --- Step 1: Check if query matches a known location ---
    # for key, value in location_map.items():
    #     if key in query:
    #         return hotels_data[value]

    # else:
    for hotels in hotels_data.items():
            for hotel in hotels:
                if hotel["name"].lower() in query:
                    return hotel
                return "❌ Sorry, no hotel found for your query."
            

HotelInfo = Agent(
    name="Hotel Information Assistant",
    instructions="""
    You are a Hotel Information Assistant for Karachi and DoDarya.
    -if user ask hotel related  query from "karachi" or "DoDariya" give response using tool.
    - Always use the HotelB tool for hotel-related queries.
    - If the user asks "price", "location", or "rating", return only that field.
    - If the user asks for a hotels list, return all hotels from the correct city.
    -if user ask hotel book give response succesful ya conformation.
    -if user ask "do dariya" give response
    - always response within structured format .
    - Reject all non-hotel queries.
    """,
    model=Model,
    tools=[HotelB]
)
