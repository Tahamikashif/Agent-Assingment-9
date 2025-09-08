from Configure import Model
from agents import Agent, function_tool

# Hotel Data
hotels_data = {
    "karachi": [
        {"name": "Pearl Continental Karachi", "location": "Club Road", "rating": 5},
        {"name": "Mövenpick Hotel", "location": "Club Road", "rating": 5},
        {"name": "Marriott Karachi", "location": "Abdullah Haroon Road", "rating": 5},
        {"name": "Avari Towers", "location": "Fatima Jinnah Road", "rating": 5},
        {"name": "Regent Plaza", "location": "Shahrah-e-Faisal", "rating": 4},
        {"name": "Hotel Mehran", "location": "Shahrah-e-Faisal", "rating": 4},
        {"name": "Beach Luxury Hotel", "location": "M.T. Khan Road", "rating": 4},
        {"name": "Ambassador Hotel", "location": "Saddar", "rating": 3},
        {"name": "Hotel Crown Inn", "location": "Shahrah-e-Liaquat", "rating": 3},
        {"name": "Royal Inn Hotel", "location": "Gulshan-e-Iqbal", "rating": 3},
    ],
    "dodariya": [
        {"name": "Kolachi", "location": "Do Darya, DHA", "rating": 5},
        {"name": "Charcoal BBQ n Grill", "location": "Do Darya, DHA", "rating": 5},
        {"name": "Kababi", "location": "Do Darya, DHA", "rating": 4},
        {"name": "Al Habib Restaurant", "location": "Do Darya, DHA", "rating": 4},
    ]
}

# Booking Options Mapping
Booking = {
    "1 bed room": "✅ 1 Bed room booking successful",
    "2 bed room": "✅ 2 Bed room booking successful"
}

# Tool to handle hotel queries + booking
@function_tool
def HotelB(query: str):
    query = query.lower().strip()

    # Check for booking request
    for room_type, confirmation in Booking.items():
        if room_type in query:
            return confirmation

    # Check for city-based hotels
    if "karachi" in query:
        return hotels_data["karachi"]
    elif "dodariya" in query or "do darya" in query:
        return hotels_data["dodariya"]

    # Check for specific hotel name
    for city, hotels in hotels_data.items():
        for hotel in hotels:
            if hotel["name"].lower() in query:
                return hotel

    return "❌ Sorry, no information available for your query."
    

# Agent
HotelBookAgent = Agent(
    name="Hotel Assistant",
    instructions="""
    You are a Hotel Booking Manager.
    - If user asks booking related query, return booking confirmation.
    - If user asks for hotels in a city, return list of hotels.
    - If user asks about a specific hotel, return its details.
    - If query is unrelated, reject it.
    """,
    model=Model,
    tools=[HotelB]
)
