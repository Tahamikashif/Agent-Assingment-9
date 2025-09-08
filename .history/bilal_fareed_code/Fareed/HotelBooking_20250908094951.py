from Configure import Model
from agents import Agent, function_tool
import random
from datetime import datetime, timedelta,
  import re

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


# Helper function: detect date format (MM/DD/YYYY)
def extract_date(text):
    date_pattern = r"\b\d{1,2}/\d{1,2}/\d{4}\b"
    match = re.search(date_pattern, text)
    if match:
        return match.group(0)
    return None




# Tool to handle hotel queries + booking
@function_tool
def HotelB(query: str):
    query = query.lower().strip()

  



@function_tool
def HotelBooking(query: str):
    global booking_context
    q = query.lower().strip()

    # Detect if query contains a date
    detected_date = extract_date(query)

    # Hotel name
    for city, hotels in hotels_data.items():
        for hotel in hotels:
            if hotel["name"].lower() in q:
                booking_context["hotel"] = hotel
                return f"Okay, I have the hotel name ({hotel['name']}). What check-in date would you like?"

    # Auto-handle check-in or check-out
    if detected_date:
        if not booking_context["check_in"]:
            booking_context["check_in"] = detected_date
            return "✅ Got the check-in date. What is the check-out date?"
        elif not booking_context["check_out"]:
            booking_context["check_out"] = detected_date
            return "✅ Got the check-out date. How many guests?"
    
    # Guests
    if "guest" in q:
        try:
            guests = int("".join([c for c in q if c.isdigit()]))
            booking_context["guests"] = guests
            return "✅ Got the guest count. How many rooms?"
        except:
            return "Please specify number of guests clearly."

    # Rooms
    if "room" in q:
        try:
            rooms = int("".join([c for c in q if c.isdigit()]))
            booking_context["rooms"] = rooms

            if all(booking_context.values()):
                booking_id = f"BK{random.randint(1000,9999)}"
                hotel = booking_context["hotel"]
                return {
                    "Booking ID": booking_id,
                    "Hotel": hotel["name"],
                    "Location": hotel["location"],
                    "Rating": f"{hotel['rating']} Stars",
                    "Check-in": booking_context["check_in"],
                    "Check-out": booking_context["check_out"],
                    "Guests": booking_context["guests"],
                    "Rooms": booking_context["rooms"],
                    "Message": f"✅ Booking confirmed at {hotel['name']} from {booking_context['check_in']} to {booking_context['check_out']}.\nBooking ID: {booking_id}"
                }
            else:
                return "Still missing some details."
        except:
            return "Please specify number of rooms clearly."

    return "I did not understand, please provide booking details step by step."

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
