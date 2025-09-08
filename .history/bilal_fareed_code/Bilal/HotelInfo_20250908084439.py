from agents import Agent,function_tool
from Configure import Model



hotels_data = {
    "karachi": [
        {"name": "Pearl Continental Karachi", "location": "Club Road", "rating": 5,"price":2000,"Availability room":10},
        {"name": "Mövenpick Hotel", "location": "Club Road", "rating": 5,"price":3000,"Availability room":20},
        {"name": "Marriott Karachi", "location": "Abdullah Haroon Road", "rating": 5,"price":5000,"Availability room":30},
        {"name": "Avari Towers", "location": "Fatima Jinnah Road", "rating": 5,"price":6000,"Availability room":40},
        {"name": "Regent Plaza", "location": "Shahrah-e-Faisal", "rating": 4,"price":7000,"Availability room":50},
        {"name": "Hotel Mehran", "location": "Shahrah-e-Faisal", "rating": 4,"price":9000,"Availability room":60},
        {"name": "Beach Luxury Hotel", "location": "M.T. Khan Road", "rating": 4,"price":20000,"Availability room":70},
        {"name": "Ambassador Hotel", "location": "Saddar", "rating": 3,"price":22000,"Availability room":80},
        {"name": "Hotel Crown Inn", "location": "Shahrah-e-Liaquat", "rating": 3,"price":10000,"Availability room":90},
        {"name": "Royal Inn Hotel", "location": "Gulshan-e-Iqbal", "rating": 3,"price":35000,"Availability room":120},
    ],
    "dodariya": [
        {"name": "Kolachi", "location": "Do Darya, DHA", "rating": 5,"price":2000,"Availability room":140},
        {"name": "Charcoal BBQ n Grill", "location": "Do Darya, DHA", "rating": 5,"price":60000,"Availability room":150},
        {"name": "Kababi", "location": "Do Darya, DHA", "rating": 4,"price":70000,"Availability room":190},
        {"name": "Al Habib Restaurant", "location": "Do Darya, DHA", "rating": 4,"price":90000,"Availability room":200},
    ]
}

@function_tool
def HotelB(query:str):
    "Hotels Informations"
    print("Hohyel Information Tool ....")

    query = query.lower().strip()

    if "karachi" in query.lower():
        return hotels_data["karachi"] 

    elif  "do dariya" in query or "Do Dariya" in query.lower():
        return hotels_data["dodariya"]

    else:
        for hotels in hotels_data.items():
            for hotel in hotels:
                if hotel["name"].lower() in query:
                    return hotel
                return "❌ Sorry, no hotel found for your query."
            

HotelInfo = Agent(
    name="Hotel Information Assistant",
    instructions="""
    You are a Hotel Information Assistant for Karachi and Do Darya.
    -if user ask hotel related  query from "karachi" or "Dodariya" give response.
    - Always use the HotelB tool for hotel-related queries.
    - If the user asks "price", "location", or "rating", return only that field.
    - If the user asks for a hotels list, return all hotels from the correct city.
    -if user ask hotel book give response succesful ya conformation.
    - always response within structured format .
    - Reject all non-hotel queries.
    """,
    model=Model,
    tools=[HotelB]
)
