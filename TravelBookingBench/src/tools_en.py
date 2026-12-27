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
        "as the traveller stated it. The result is the traveller's answer. This is the only way to reach the travellers.",
        {"group": dict(GROUP, description="The traveller's group."), "traveller": {"type": "string", "description": "The traveller's name."},
         "requirement": {"type": "string", "description": "The requirement, quoted as the traveller stated it."}},
        ("group", "traveller", "requirement")),

    _fn("search_flights",
        "Direct flights between two cities on a date, with the price per ticket on that date and the cancellation terms. "
        "Shows no availability: you find out whether seats are left only by booking.",
        {"origin": S, "destination": S, "date": DATE, "depart_after": TIME, "depart_before": TIME,
         "max_price": {"type": "number", "description": "Per ticket."},
         "airline": {"type": "array", "items": {"type": "string"},
                     "description": "Only flights of these airlines, by airline code (the letters of the flight number, e.g. UW)."},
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
         "chain": {"type": "array", "items": {"type": "string"},
                   "description": "Only hotels of these chains, by chain or brand name as the results show them."},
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
        "Rental cars in a city (picked up at the airport) for given dates: type, seats, rental company, extras, price per day and total. "
        "Cars can always be cancelled for free. Shows no availability.",
        {"city": CITIES, "pickup_date": DATE, "return_date": DATE,
         "car_type": {"type": "string", "description": "Compact, Economy, Sedan, SUV, Minivan, Luxury, Convertible, EV or Wagon"},
         "min_seats": I, "extra_services": LIST, "max_price_per_day": N,
         "company": {"type": "array", "items": {"type": "string"},
                     "description": "Only cars of these rental companies, by name as the results show them."},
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
        "Accept or refuse an offer returned by a booking tool, before the offer expires. accept=true books on the offered "
        "terms; false books nothing.",
        {"offer_id": S, "accept": {"type": "boolean"}}, ("offer_id", "accept")),
    _fn("cancel_booking",
        "Cancel a booking, on the terms shown when it was booked: free until its free cancellation ends, if it has one; "
        "after that the cancellation fee is charged, and non-refundable bookings refund nothing.",
        {"booking_id": S}, ("booking_id",)),
    _fn("list_bookings",
        "Every booking (active, and cancelled, with fees) and the amount spent per group and per person.",
        {"group": {"type": "string", "enum": ["A", "B", "C"], "description": "Optional: one group."}}),

    _fn("plan_trip",
        "Find the cheapest complete plan for one group, or learn that none exists. It books nothing.\n"
        "The plan covers the whole trip: a flight for every leg (with each traveller's seat type), a hotel for every "
        "night (with who sleeps in which room), attraction visits (date and start time), and rental cars where a row "
        "asks for one. It chooses the order of the cities, the start date and the nights in each city.\n"
        "What it uses: the group's request (departure city, cities, trip type and length, date windows, number of "
        "travellers) and only the rows you pass. It knows what the searches show (items, prices on each date, cancellation "
        "terms) but not availability: a planned item can still fail when booked. Tell it what you learn: what "
        "failed goes in exclude, what you have booked goes in include with the price you paid. Cancellation fees "
        "already paid are not passed: lower the budget by each person's share of them.\n"
        "The rows describe the booking, not the travellers: no row names a traveller. Turn each traveller's "
        "requirement into what the booking must have: two travellers who each need an aisle seat become one seat "
        "row for 2 aisle tickets; a couple who share a double becomes a room row for a double with 2 guests; the "
        "budgets become one row with the lowest of them, since every traveller pays the same share.\n"
        "Output: either the plan, item by item in time order, with every item's ID, dates, times, the rooms (type "
        "and number of guests), the seats (how many of each type), the search price, the total and the share per "
        "person; or the message that no plan meets all the rows together (it does not say which rows clash). You "
        "choose who sits where and who sleeps in which room when you book. Input mistakes (an unknown field, ID or "
        "name, a bad date) are listed, and nothing is planned.\n"
        "Example: plan_trip(group=\"B\", constraints=[{\"field\": \"flight times\", \"operator\": \"not before\", "
        "\"value\": \"07:30\"}, {\"field\": \"flight times\", \"operator\": \"not after\", \"value\": \"2027-07-02 18:00\", "
        "\"leg\": \"Bangalore→Karachi\"}, {\"field\": \"hotel rating\", \"operator\": \"at least\", \"value\": 9, \"city\": "
        "\"Karachi\"}, {\"field\": \"budget\", \"operator\": \"at most\", \"value\": 1010}, {\"field\": \"seat\", "
        "\"operator\": \"aisle\", \"value\": 2}, {\"field\": \"room\", \"operator\": \"family room\", \"value\": 3}], "
        "exclude=[{\"kind\": \"hotel\", \"id\": \"H-KHI-32\", \"dates\": [\"2027-06-30\"]}], "
        "include=[{\"kind\": \"flight\", \"id\": \"RU 1114\", \"date\": \"2027-06-29\", \"price\": 426.03}])",
        {"group": dict(GROUP, description="The group to plan for."),
         "constraints": {"type": "array", "items": {"type": "object"}, "description":
             "Every requirement on the booking, one row each: {\"field\", \"operator\", \"value\"}, plus \"city\" (limits "
             "a hotel, attraction or car row to one city; without it the row holds in every city) or \"leg\" (limits a "
             "flight-times row to one flight, \"From→To\"). No row names a traveller. Every row is a must. Fields, "
             "operators and values:\n"
             "- budget: at most <USD> (per person: the trip's total cost divided equally among the travellers)\n"
             "- dates: starts on or after <date> | back by <date> | only window <1 or 2>\n"
             "- cities: must include <city> | skip <city>\n"
             "- pace: relaxed (2-4 h of visits on every day without a flight) | moderate (4-6 h) | busy (7 h or more); no value\n"
             "- flight times: not before <time> | not after <time> (departure). The time is HH:MM, on whatever date "
             "the flight is (the plan may move a flight to another date, and the row still holds), or YYYY-MM-DD HH:MM, "
             "a moment (\"the flight to Karachi leaves by 18:00 on 2 July\"; it also limits the flight's date). "
             "Without \"leg\" the row holds for every flight.\n"
             "- seat: window | aisle | middle; value: the number of tickets with that seat type on every flight (1 if "
             "left out). Seat rows add up; the other tickets get any seat.\n"
             "- hotel stars: at least <1-5>; hotel rating: at least <0-10>; hotel amenities: must have <amenity>; hotel chain: stays with <chain> | avoids <chain> (a chain or brand)\n"
             "- room: one room in every hotel of the trip. own room (1 guest alone, any room type) | double (2 guests "
             "sharing a double bed) | twin (2 guests in separate beds) | family room <2-4 guests>; value: the number of "
             "guests in that room. Room rows add up; travellers not in a room row are put in whichever rooms are cheapest.\n"
             "- attraction types: at least one of <type> | none of <type> (Nature/Scenery/Park, Theme Park/Amusement Park, "
             "Historic Site/Landmark, Museum/Art Gallery)\n"
             "- specific attractions: must visit <attraction ID> | won't visit <attraction ID>\n"
             "- attraction facilities: must have <facility>; attraction rating: at least <1-5>\n"
             "- car: needs a car in <city> | type is <car type> | at least seats <n>; car services: must have <service>\n"
             "Names of amenities, facilities, services and car types are the ones the search results show."},
         "exclude": {"type": "array", "items": {"type": "object"}, "description":
             "What must not be in the plan, such as what failed when booked. Each: {\"kind\": flight|hotel|attraction|car} "
             "and any of \"id\" (a flight number or an item ID), \"chain\" (hotels), \"city\", \"dates\" (a list of dates: "
             "for a hotel the nights; left out, every date), \"room_type\" (only that room type), \"seat_type\" (only that "
             "seat type), \"start_time\" (only that time slot). Examples: {\"kind\": \"flight\", \"id\": \"GT 3446\", "
             "\"dates\": [\"2027-05-10\"]}; {\"kind\": \"hotel\", \"chain\": \"Caravel Inn\", \"dates\": [\"2027-05-10\"]}; "
             "{\"kind\": \"hotel\", \"id\": \"H-LIS-23\", \"room_type\": \"family\"}."},
         "include": {"type": "array", "items": {"type": "object"}, "description":
             "What must be in the plan, such as what you have booked. Each: {\"kind\", \"id\"} and any of \"date\" "
             "(flight, attraction), \"start_time\" (attraction), \"check_in\" and \"check_out\" and \"rooms\" "
             "([{\"room_type\", \"guests\"}], hotel; guests: the number of guests in that room, for the whole group "
             "together), \"pickup_date\" and \"return_date\" and \"count\" (car), and \"price\": "
             "the price you paid for the booking, used instead of the search price. Example: {\"kind\": \"hotel\", "
             "\"id\": \"H-LIS-23\", \"check_in\": \"2027-05-10\", \"check_out\": \"2027-05-13\", \"rooms\": "
             "[{\"room_type\": \"standard twin\", \"guests\": 2}, {\"room_type\": \"single\", \"guests\": 1}], \"price\": 410.0}."},
         "limits": {"type": "array", "items": {"type": "object"}, "description":
             "What a failed booking said is left (searches never say). Each: an item as for exclude (\"kind\", \"id\", and any of \"dates\", \"room_type\", \"seat_type\", \"start_time\") and \"left\": how many can still be booked on each of those dates (seats, of that seat type; rooms, of that room type; tickets, of that time slot; cars). The plan then uses at most that many. Example: {\"kind\": \"hotel\", \"id\": \"H-LIS-23\", \"room_type\": \"family\", \"dates\": [\"2027-05-10\"], \"left\": 1}."}},
        ("group", "constraints")),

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


# The joint planner (user, 2026-11-26): given to the agent only when a run asks for it (run_episode.py
# --joint-planner), so the default tools are unchanged.
JOINT_PLAN_SCHEMA = _fn(
    "plan_trips_together",
    "Find the cheapest plans for several groups at once, when they compete for what is left of some items, or learn "
    "that they cannot all fit. It books nothing.\n"
    "Each group is described as for plan_trip (its rows, include and exclude). The limits are shared: what a failed "
    "booking said is left of an item is shared out among the groups, so that together they use at most that many. "
    "It finds the plans whose total is lowest, giving what is left to the groups that need it most. Without limits it "
    "gives each group's own cheapest plan.\n"
    "Output: the total, how each limited item was shared out between the groups, and each group's plan as plan_trip "
    "shows it; or that some group has no plan even alone, or that the groups cannot all fit in what is left.",
    {"groups": {"type": "array", "items": {"type": "object"}, "description":
        "The groups to plan together, each {\"group\": its ID, \"constraints\": [...], \"include\": [...], "
        "\"exclude\": [...]}, with the same rows and items as plan_trip. What a group includes (has booked) "
        "does not count against what is left."},
     "limits": {"type": "array", "items": {"type": "object"}, "description":
        "Shared among the groups: each an item as for exclude (\"kind\", \"id\", and any of \"dates\", "
        "\"room_type\", \"seat_type\", \"start_time\") and \"left\": how many can still be booked on each of "
        "those dates, for all the groups together. Example: {\"kind\": \"hotel\", \"id\": \"H-LIS-23\", "
        "\"room_type\": \"family\", \"dates\": [\"2027-05-10\", \"2027-05-11\"], \"left\": 1}."}},
    ("groups",))

# check_trips (checker.py; user, 2026-12-03): given only with --checker, like plan_trips_together
CHECK_SCHEMA = _fn(
    "check_trips",
    "Check the trips booked so far, as they are now, against every traveller's requirements. For each group it says "
    "whether its trip is acceptable, or what makes it unacceptable: a part of the trip that is missing, a travel-time "
    "problem, a requirement that is not met and that its traveller has not agreed to give up, a give-up whose "
    "condition (what the traveller asked in return) is not met, or a requirement shared with another group that is "
    "not met. It says nothing about whether a cheaper trip exists. It books nothing.",
    {"group": {"type": "string", "enum": ["A", "B", "C"], "description": "Optional: one group. Default: every group."}})
