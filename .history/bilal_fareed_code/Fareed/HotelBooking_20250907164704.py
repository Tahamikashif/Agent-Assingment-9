from Configure import Model
from agents import Agent,function_tool


hotels_data = {
    "karachi": [
        {"name": "Pearl Continental Karachi", "location": "Club Road", "rating": 5,},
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

Booking = ["1 Bed room with sofa chair washroom","2 Bed room with sofa chair washroom Draing rooms"] == ["1 bed rooms booking succesful","2 bed room booking succesful"]

@function_tool
def HotelB(query:str,booking:str):

    if hotels_data == query["karachi"].lower():
        hotels_data["karachi"] or booking == Booking

    elif hotels_data == query["dodariya" or "DoDariya"].lower():
        hotels_data["dodariya"] or booking == Booking

    else:
        return f"Sorry do not have information about yourquestion"

       


HotelBookAgent = Agent(name="Hotel Assistant",instructions="""
 
   you are Hotel Booking manager
   if user ask  Booking related from Hotel list give answer 
   -if user ask any thing else doesnot answer
   

""", model=Model,tools=[HotelB])