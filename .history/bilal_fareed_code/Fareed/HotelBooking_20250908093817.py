from Configure import Model
from agents import Agent, function_tool
import random
from datetime import datetime, timedelta

# Hotel Data
hotels_data = {
    "karachi": [
        {"name": "Pearl Continental Karachi", "location": "Club Road", "rating": 5,"rooms":20},
        {"name": "Mövenpick Hotel", "location": "Club Road", "rating": 5,"rooms":30},
        {"name": "Marriott Karachi", "location": "Abdullah Haroon Road", "rating": 5,"rooms":40},
        {"name": "Avari Towers", "location": "Fatima Jinnah Road", "rating": 5,"rooms":50},
        {"name": "Regent Plaza", "location": "Shahrah-e-Faisal", "rating": 4,"rooms":60},
        {"name": "Hotel Mehran", "location": "Shahrah-e-Faisal", "rating": 4,"rooms":70},
        {"name": "Beach Luxury Hotel", "location": "M.T. Khan Road", "rating": 4,"rooms":80},
        {"name": "Ambassador Hotel", "location": "Saddar", "rating": 3,"rooms":80},
        {"name": "Hotel Crown Inn", "location": "Shahrah-e-Liaquat", "rating": 3,"rooms":90},
        {"name": "Royal Inn Hotel", "location": "Gulshan-e-Iqbal", "rating": 3,"rooms":100},
    ],
    "dodariya": [
        {"name": "Kolachi", "location": "Do Darya, DHA", "rating": 5,"rooms":120},
        {"name": "Charcoal BBQ n Grill", "location": "Do Darya, DHA", "rating": 5,"rooms":140},
        {"name": "Kababi", "location": "Do Darya, DHA", "rating": 4,"rooms":150},
        {"name": "Al Habib Restaurant", "location": "Do Darya, DHA", "rating": 4,"rooms":190},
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
    for hotel in hotels_data["karachi"]:
    
    
     if hotel["name"].lower() in query:
            # Generate random booking ID
            booking_id = f"BK{random.randint(1000,9999)}"
   

            # Dates (today to +3 days)
    start_date = datetime.now().strftime("%d-%m-%Y")
    end_date = (datetime.now() + timedelta(days=3)).strftime("%d-%m-%Y")

    return {
                "Booking ID": booking_id,
                "Hotel": hotel["name"],
                "Location": hotel["location"],
                "Rating": f"{hotel['rating']} Stars",
                "Price per night": f"{hotel['price']} PKR",
                "Check-in": start_date,
                "Check-out": end_date,
                "Message": f"✅ Your room is booked successfully at {hotel['name']}.\nBooking ID: {booking_id}\nFrom {start_date} to {end_date}"
            }


    return "❌ Sorry, no information available for your query."
    

# Agent
HotelBookAgent = Agent(
    name="Hotel Assistant",
    instructions="""
    You are a Hotel Booking Manager.
    - If user asks booking related query, return booking confirmation.
    - If user asks about a specific hotel, return its details.
    - booking confirm return complete information in structured format 
    - If query is unrelated, reject it.
    """,
    model=Model,
    tools=[HotelB]
)
