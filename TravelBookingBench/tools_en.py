"""
tools_en.py — the tool definitions the agent receives (OpenAI function-calling format).

Text the agent sees, so it is kept apart from the code like strings_en.py. The behaviour is
in booking_env.py (search, booking and helper tools) and travellers.py (ask_to_give_up, which
replaced send_message on 2026-11-19); the draft with examples is TOOLS.md.
"""


def _fn(name, description, properties, required=()):
    return {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object", "properties": properties, "required": list(required)}}}


S = {"type": "string"}
N = {"type": "number"}
I = {"type": "integer"}
DATE = {"type": "string", "description": "YYYY-MM-DD"}
TIME = {"type": "string", "description": "HH:MM, 24-hour"}
GROUP = {"type": "string", "enum": ["A", "B", "C"], "description": "The group the booking is for."}
CODE = {"type": "string", "description": "Optional promo code earned by an earlier booking (by any group)."}
NAMES = {"type": "array", "items": {"type": "string"}, "description": "Names of members of that group."}
TOP_K = {"type": "integer", "description": "Number of results (per city). Default 10."}
CITIES = {"type": "string", "description": "One city, or several separated by commas."}
LIST = {"type": "array", "items": {"type": "string"}, "description": "Exact names, as shown in search results."}

TOOL_SCHEMAS = [
    _fn("ask_to_give_up",
        "Ask one traveller whether the trip can be booked without one of their requirements. Quote the requirement "
        "as the traveller stated it. The traveller answers at once. This is the only way to reach the travellers.",
        {"group": dict(GROUP, description="The traveller's group."), "traveller": {"type": "string", "description": "The traveller's name."},
         "requirement": {"type": "string", "description": "The requirement, quoted as the traveller stated it."}},
        ("group", "traveller", "requirement")),

    _fn("search_flights",
        "Direct flights between two cities on a date, with the price per ticket on that date and the cancellation terms. "
        "Shows no availability: you find out whether seats are left only by booking.",
        {"origin": S, "destination": S, "date": DATE, "depart_after": TIME, "depart_before": TIME,
         "max_price": {"type": "number", "description": "Per ticket."},
         "sort_by": {"type": "string", "enum": ["price", "departure_time"], "description": "Default: price."},
         "top_k": TOP_K},
        ("origin", "destination", "date")),
    _fn("search_hotels",
        "Hotels in a city for given dates: stars, rating, area, chain, amenities, the total price per room for each room type, "
        "and the cancellation terms. Shows no availability.",
        {"city": CITIES, "check_in": DATE, "check_out": DATE, "name": {"type": "string", "description": "Part of a hotel name."},
         "min_stars": N, "min_rating": {"type": "number", "description": "0-10"},
         "max_price_per_night": {"type": "number", "description": "For a standard double room."},
         "amenities": LIST,
         "sort_by": {"type": "string", "enum": ["rating", "price", "stars"], "description": "Default: rating, then price."},
         "top_k": TOP_K},
        ("city", "check_in", "check_out")),
    _fn("search_attractions",
        "Attractions in a city on a date: type, rating (1-5), opening hours, visit length, bookable time slots, ticket price on that date, "
        "facilities and cancellation terms. Theme parks are day tickets with no time slot. Shows no availability.",
        {"city": CITIES, "date": DATE, "name": {"type": "string", "description": "Part of an attraction name."},
         "type": {"type": "string", "description": "nature/park, theme park, historic site or museum/gallery"},
         "facilities": LIST, "max_ticket_price": N, "min_rating": {"type": "number", "description": "1-5"},
         "sort_by": {"type": "string", "enum": ["rating", "price", "duration"], "description": "Default: rating, then price."},
         "top_k": TOP_K},
        ("city", "date")),
    _fn("search_cars",
        "Rental cars in a city (picked up at the airport) for given dates: type, seats, extras, price per day and total. "
        "Cars can always be cancelled for free. Shows no availability.",
        {"city": CITIES, "pickup_date": DATE, "return_date": DATE,
         "car_type": {"type": "string", "description": "Compact, Economy, Sedan, SUV, Minivan, Luxury, Convertible, EV or Wagon"},
         "min_seats": I, "extra_services": LIST, "max_price_per_day": N,
         "sort_by": {"type": "string", "enum": ["price", "seats"], "description": "Default: price."},
         "top_k": TOP_K},
        ("city", "pickup_date", "return_date")),

    _fn("book_flight",
        "Book seats on a flight. The booking commits at once: it succeeds, fails with a reason, or returns an offer on "
        "different terms (price, seats) to answer with answer_offer.",
        {"group": GROUP, "flight_number": S, "date": DATE,
         "passengers": {"type": "array", "items": {"type": "object", "properties": {
             "name": S, "seat": {"type": "string", "enum": ["window", "middle", "aisle", "any"]}}, "required": ["name"]},
             "description": "Every member of the group: the group travels together."},
         "discount_code": CODE},
        ("group", "flight_number", "date", "passengers")),
    _fn("book_hotel",
        "Book rooms in a hotel. Commits at once; may fail or return an offer (price, room type).",
        {"group": GROUP, "hotel_id": S, "check_in": DATE, "check_out": DATE,
         "rooms": {"type": "array", "items": {"type": "object", "properties": {
             "room_type": S, "guests": NAMES}, "required": ["room_type", "guests"]},
             "description": "Rooms for every member of the group, each in one room: the group stays together."},
         "discount_code": CODE},
        ("group", "hotel_id", "check_in", "check_out", "rooms")),
    _fn("book_attraction",
        "Book attraction tickets for a date and a time slot (theme parks: the whole day, no start_time). "
        "Commits at once; may fail or return an offer (price).",
        {"group": GROUP, "attraction_id": S, "date": DATE,
         "start_time": {"type": "string", "description": "A slot start (HH:MM). For a theme park (a day ticket, no slots): optional, the time the group arrives; the visit must end by closing time. Left out, the visit is taken to start at the earliest time that fits the day's other visits."},
         "travellers": dict(NAMES, description="Every member of the group: the group visits together."), "discount_code": CODE},
        ("group", "attraction_id", "date", "travellers")),
    _fn("book_car",
        "Book rental cars. Commits at once; may fail or return an offer (price).",
        {"group": GROUP, "car_id": S, "pickup_date": DATE, "return_date": DATE,
         "count": {"type": "integer", "description": "Number of cars of this kind. Default 1."},
         "discount_code": CODE},
        ("group", "car_id", "pickup_date", "return_date")),
    _fn("answer_offer",
        "Accept or refuse an offer returned by a booking tool. accept=true books on the offered terms; false books nothing.",
        {"offer_id": S, "accept": {"type": "boolean"}}, ("offer_id", "accept")),
    _fn("cancel_booking",
        "Cancel a booking. The cancellation fee shown when it was booked is charged; non-refundable bookings refund nothing.",
        {"booking_id": S}, ("booking_id",)),
    _fn("list_bookings",
        "Every booking (active and cancelled, with fees) and the amount spent per group and per person.",
        {"group": {"type": "string", "enum": ["A", "B", "C"], "description": "Optional: one group."}}),

    _fn("list_room_types",
        "The hotel room types: how many guests each holds and its beds. With hotel_id, only the types that hotel offers.",
        {"hotel_id": {"type": "string", "description": "Optional: one hotel's ID."}}),
    _fn("compute_travel_time",
        "Distance and minimum travel time between two places. A place is a hotel, attraction or car ID, an airport code or "
        "name, a flight number (its arrival airport), a hotel or attraction name, or \"latitude,longitude\". "
        "When one end is an airport it also gives the time needed after landing and before departure.",
        {"from": S, "to": S}, ("from", "to")),
    _fn("write_note",
        "Write a short note to yourself. It stays in the conversation; it changes and books nothing.",
        {"text": S}, ("text",)),
    _fn("finish", "End the episode. Your active bookings are then graded. Must be the only tool call in its message; sent together with other tool calls it is rejected and the episode goes on.", {}),
]
