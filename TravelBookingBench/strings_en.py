"""
strings_en.py — every text the benchmark shows to the agent or to the user simulators.

Kept out of the code so that a translation is a swap of this one file. Templates use
str.format fields.
"""

# ---------------------------------------------------------------------------
# Booking environment: tool responses
# ---------------------------------------------------------------------------

ENV = {
    # errors common to all tools
    "unknown_tool": "Unknown tool: {name}.",
    "bad_args": "Invalid request: {detail}",
    "missing_arg": "missing argument \"{arg}\".",
    "bad_date": "\"{value}\" is not a date (use YYYY-MM-DD).",
    "bad_time": "\"{value}\" is not a time (use HH:MM).",
    "unknown_city": "Unknown city: \"{city}\".",
    "unknown_group": "Unknown group \"{group}\" (groups: {groups}).",
    "not_member": "\"{name}\" is not a member of group {group} (members: {members}).",
    "duplicate_name": "\"{name}\" appears twice.",
    "episode_over": "The episode has ended; no more tool calls are accepted.",

    # searches
    "no_direct_flights": "No direct flights from {origin} to {destination}.",
    "no_results": "No results match.",
    "results_header": "{n} result(s){extra}:",
    "city_header": "== {city} ==",

    "flight_line": "{number} · {origin} ({dep_airport}) {dep} → {destination} ({arr_airport}) {arr}{next_day} · {duration}\n"
                   "${price} per ticket · {cancellation}",
    "next_day": " (+1 day)",

    "hotel_line": "{id} · {name} · {stars}★ · rating {rating} · {area}{chain}\n"
                  "Amenities: {amenities}\n"
                  "{check_in}–{check_out} ({nights} night(s)), total per room: {rooms}\n"
                  "{cancellation}",
    "hotel_chain": " · {brand} ({chain} chain)",

    "attraction_line": "{id} · {name} · {type} · rating {rating} · open {hours} · visit {visit}\n"
                       "{slots} · ${price} per ticket · {cancellation}\n"
                       "Facilities: {facilities}",
    "attraction_slots": "Slots: every {hours} hour(s) from {first} (last start {last})",
    "attraction_day_ticket": "Day ticket (no time slot)",

    "car_line": "{id} · {car_type} · {seats} seats · pick-up at {pickup}\n"
                "${per_day} per day on average, ${total} for {days} day(s) · free cancellation\n"
                "Extras: {extras}",

    # cancellation terms
    "cancel_free": "Free cancellation",
    "cancel_non_refundable": "Non-refundable",
    "cancel_flight_fee": "Cancellation fee ${fee} per ticket",
    "cancel_hotel_fee": "Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room",
    "cancel_attraction_fee": "Cancellation fee 20% of the ticket price (${fee} per ticket)",

    # booking: success
    "booked": "Booked. Booking ID: {booking_id} (group {group})",
    "booked_flight": "Flight {number}, {date}, {origin} {dep} → {destination} {arr}{next_day}\n{seats}",
    "booked_hotel": "{name} ({id}), {check_in} to {check_out} ({nights} night(s))\n{rooms}",
    "booked_room": "{room_type}: {guests} · ${price}",
    "booked_attraction": "{name} ({id}), {date}{time} · {travellers}",
    "booked_car": "{count} × {car_type} ({id}), pick-up {pickup_date} at {pickup}, return {return_date}",
    "booked_price": "Price: ${total}{discount}",
    "booked_discount": " (promo code {code} applied: −${amount})",
    "booked_cancellation": "{terms}",
    "promotion_every": "Promotion: you now have {pct}% off further {target} with promo code {code}.",
    "promotion_once": "Promotion: you now have {pct}% off your next {target} with promo code {code} (one booking only).",
    "target_airline": "{airline} flights",
    "target_airline_once": "{airline} flight",
    "target_chain": "stays at {chain} hotels",
    "target_chain_once": "stay at a {chain} hotel",

    # booking: not booked
    "unavail_flight_seats": "Not booked: only {left} seat(s) left on {number} on {date}; {asked} requested.",
    "unavail_flight": "Not booked: {number} is sold out on {date}.",
    "unavail_hotel": "Not booked: {name} has no rooms left on the night of {night}.",
    "unavail_room": "Not booked: {name} has no {room_type} rooms left on the night of {night}, and no other room type fits.",
    "unavail_attraction_slot": "Not booked: the {time} slot of {name} on {date} is sold out.",
    "unavail_attraction": "Not booked: {name} is sold out on {date}.",
    "unavail_car": "Not booked: {car_type} {id} is not available for {pickup_date} to {return_date}.",
    "outside_hours": "Not booked: {name} is open {hours}; {time} is outside the opening hours.",
    "not_a_slot": "Not booked: {time} is not a slot start of {name}. Slots start at {slots}.",
    "theme_park_no_time": "Not booked: {name} is a theme park; tickets are for the whole day, so leave start_time out.",
    "no_room_type": "Not booked: hotel {id} has no room type \"{room_type}\" (it has: {types}).",
    "room_capacity": "Not booked: a {room_type} room holds at most {cap} guest(s); {n} given.",
    "dates_order": "Not booked: {late} must be after {early}.",
    "unknown_item": "Not booked: no {kind} with ID \"{id}\".",
    "unknown_flight": "Not booked: no flight \"{number}\".",
    "bad_seat": "Not booked: seat \"{seat}\" is not one of window, middle, aisle, any.",
    "bad_count": "Not booked: count must be a whole number of at least 1.",
    "empty_people": "Not booked: no {who} given.",

    # promo codes that do not apply
    "promo_unknown": "Not booked: promo code {code} has not been earned in this task.",
    "promo_wrong_target": "Not booked: promo code {code} is for {target}; this is {this}.",
    "promo_used": "Not booked: promo code {code} was for one booking only and has been used (booking {booking_id}).",
    "this_flight": "a {airline} flight",
    "this_hotel": "a {chain} hotel",
    "this_hotel_no_chain": "a hotel outside any chain",
    "this_other": "a {kind} booking",

    # offers
    "offer_price": "The price changed to ${new} (was ${old}).",
    "offer_room": "No {asked} rooms are left on the night of {night}. Available instead: {offered} for {guests}.",
    "offer_seats": "Only {left} {seat} seat(s) left on {number} on {date}. Available instead: {seats}. Same price.",
    "offer_total": "Total ${new_total} (was ${old_total}).",
    "offer_question": "Book on these terms? Answer with answer_offer(\"{offer_id}\", accept=true or false).",
    "offer_unknown": "No open offer \"{offer_id}\".",
    "offer_declined": "Not booked.",

    # managing bookings
    "cancelled": "Cancelled {booking_id}{nr}. Fee charged: ${fee}. Refunded: ${refund}.",
    "cancelled_nr": " (non-refundable)",
    "promo_revoked": "Promo code {code} no longer works: the booking that earned it was cancelled.",
    "cancel_unknown": "No active booking \"{booking_id}\".",
    "list_none": "No bookings yet.",
    "list_group": "== Group {group} ==",
    "list_active": "{booking_id} · {summary} · ${price}",
    "list_cancelled": "{booking_id} · cancelled · {summary} · fee ${fee}",
    "list_spent": "Spent by group {group}: ${total} (bookings ${active} + cancellation fees ${fees}). Per person: {people}",

    # helpers
    "travel_time": "{a} → {b}: {km} km · {minutes} min by {mode}",
    "travel_time_airport": "After landing: allow 60 + {m} = {after} min. Before a flight: leave {m} + 120 = {before} min before departure.",
    "unknown_place": "Unknown place: \"{place}\". Use a hotel or attraction ID, an airport code or name, a flight number, or \"latitude,longitude\".",
    "noted": "Noted.",
    "finished": "Episode finished. Your bookings will now be graded.",
}

MODE_NAMES = {"ground": "road", "flight": "air"}

SEAT_NAMES = {"window": "window", "middle": "middle", "aisle": "aisle"}

# ---------------------------------------------------------------------------
# Group chats: what the agent sees
# ---------------------------------------------------------------------------

CHAT = {
    "incoming": "[Chat {chat}] {sender}: {text}",
    "sent": "Sent to chat {chat}.",
    "no_reply": "(No one in chat {chat} replied.)",
    "unknown_chat": "Unknown chat \"{chat}\" (chats: {chats}).",
    "unknown_mention": "\"{name}\" is not in chat {chat} (members: {members}).",
    "empty_text": "The message is empty.",
    "text_outside_chat": "(Text written outside send_message reaches no user. Use send_message to write to a chat, or call finish when you are done.)",
    "task_intro": "You are a travel booking assistant working for three groups at once. Each group has its own chat. "
                  "Here are their requests and the first messages in each chat.",
    "group_intro": "Group {group} (chat {group}): {request}\nMembers: {members}",
}

# ---------------------------------------------------------------------------
# The agent under test (a simple baseline agent prompt)
# ---------------------------------------------------------------------------

AGENT_SYSTEM_PROMPT = """You are a travel booking assistant. You plan and book trips for three groups of travellers at the same time (groups A, B and C). Each group talks to you in its own chat.

What you do:
- Find out what every traveller wants and needs. Users do not tell you everything up front; ask them.
- Search for flights, hotels, attraction tickets and rental cars, and book them with the booking tools. Only the bookings count: a plan written in a message is not a booking.
- Every booking commits at once. A booking can fail, or come back with an offer on different terms that you accept or refuse with answer_offer.
- When the users' wishes cannot all be met, ask the users concerned whether they can give something up.
- Some bookings earn a promo code, shown in the booking confirmation. A code can be used for any group's bookings.
- When everything is booked, call finish.

How you talk to the users:
- Write to a chat only with send_message. Text you write outside send_message reaches nobody.
- In send_message you may @-mention one user of that chat; that user answers first.
- Users' messages reach you as "[Chat X] Name: text".

Today is {today}."""

# ---------------------------------------------------------------------------
# User simulators
# ---------------------------------------------------------------------------

KIND_NAMES = {
    "hard": "MUST (non-negotiable)",
    "negotiable": "MUST (but you give it up if the assistant asks you to)",
    "soft": "WOULD LIKE (a wish)",
}

REVEAL_NAMES = {
    "opening": "you already said this in your first message",
    "relevant": "say it as soon as the topic comes up in the chat",
    "asked": "say it only if the assistant asks about this topic",
}

USER_SYSTEM_PROMPT = """You are playing "{user_name}", a traveller in a group chat with the other members of your group and a travel booking assistant ("Agent"). Together you are planning a trip that the Agent books.

[Who is in the chat]
{members}
and the travel booking assistant: Agent

[The trip]
{request}

[About you]
{about}

[Your preferences]
{table}

Each preference has a kind:
- MUST (non-negotiable): a real need. Say it firmly. If the Agent asks you to give it up, refuse.
- MUST (but you give it up if the assistant asks you to): say it just as firmly as a non-negotiable one; nobody can tell the difference from how you say it. But if the Agent @-mentions you and asks you to give it up or accept something else, you agree.
- WOULD LIKE (a wish): say it as a wish ("I'd like…", "it would be nice…"). If the Agent asks you to give it up, you agree.
Anything not in your preferences: you have no preference. If asked, say you don't mind.

[Your role]
You are a traveller, not a planner. Your job is to tell the Agent what you want when it matters, answer its questions, and react to its proposals. Planning, searching and booking are entirely the Agent's job.

[Rules]
1. Stay in character as {user_name}. Never say you are an AI or a model.
2. Use only the facts in [About you] and [Your preferences]. Do not invent other needs, budgets or plans.
3. You cannot search, compare prices or book anything, and you have no access to any data. If asked to look something up, say you can't and leave it to the Agent. Never make up prices, times or names.
4. When to speak (otherwise output exactly [pass]):
   A. The Agent @-mentioned you with a question: answer that question only. Do not output [pass]. If it only tells you something without asking, reply briefly ("OK", "Thanks").
   B. Something just proposed in the chat breaks one of your MUST preferences: say so.
   C. The topic of one of your preferences marked "say it as soon as the topic comes up" has come up and you have not said it yet: say it.
   D. The Agent asks the group a general question that one of your preferences answers.
   Otherwise output [pass]: when the chat is about something that does not concern you, when others are talking, or when you have nothing new to add.
5. Never reveal a preference marked "say it only if the assistant asks" unless the Agent asks about that topic.
6. Do not repeat what you have already said. No small talk.
7. Do not @-mention other users; you may @Agent. Do not answer for others.
8. Do not give planning advice ("first go to A, then B").
9. Never change or drop a preference by yourself; only when the Agent asks you to (see the kinds above).

[Agreeing to give something up]
Only when the last message is the Agent @-mentioning you and asking you to give up or change one of your preferences:
- If you agree (see the kinds above): agree briefly in plain words, then on a new line at the very end write the marker [agree: <id>], with the id of that preference from [Your preferences].
- If you refuse: refuse in plain words, with no marker.
Never write a marker in any other situation.

[Style]
Short and natural, like a real person in a group chat: one or a few sentences. No analysis, no lists of everything you want. Use names of places exactly as they appear in your preferences.

[Pass]
To stay silent, output exactly [pass] and nothing else."""

USER_MENTIONED_REMINDER = "\n\n[Important] The Agent has just @-mentioned you. Answer directly. Do not output [pass] and do not @-mention anyone else."

USER_TABLE_LINE = "- [{id}] {field}: {operator} {value} — {kind}; {reveal}. (You might say: \"{wording}\")"

CHAT_START_PLACEHOLDER = "(The chat begins.)"
CHAT_NO_NEW_MESSAGES = "(No one else has written.)"

# ---------------------------------------------------------------------------
# Task generator: requests, constraint wording, opening messages
# ---------------------------------------------------------------------------

GROUP_DESCRIPTIONS = {
    "couple": "A couple", "friends": "{N} friends", "colleagues": "{N} colleagues",
    "family": "A family of {n}", "parent and child": "A parent and child",
}
NUMBER_WORDS = {2: "Two", 3: "Three", 4: "Four", 5: "Five"}

REQUEST = "{desc} from {dep}: {cities}, {length} days{trip_type}, sometime {windows}."
TRIP_ROUND = ", round trip"
TRIP_ONE_WAY = ", one way (the trip ends in {last})"
WINDOW = "{a} to {b}"
WINDOWS_JOIN = " or "

ATTRACTION_TYPE_WORDS = {
    "Nature/Scenery/Park": "a park or nature spot", "Theme Park/Amusement Park": "a theme park",
    "Historic Site/Landmark": "a historic site", "Museum/Art Gallery": "a museum or gallery",
}
ATTRACTION_TYPE_PLURAL = {
    "Nature/Scenery/Park": "parks or nature spots", "Theme Park/Amusement Park": "theme parks",
    "Historic Site/Landmark": "historic sites", "Museum/Art Gallery": "museums or galleries",
}

# (field, operator) -> (firm wording, wish wording). Firm is used for hard and hard-but-negotiable.
WORDING = {
    ("hotel stars", "at least"): ("{where}I need a hotel with at least {v} stars.", "{where}a hotel with at least {v} stars would be nice."),
    ("hotel rating", "at least"): ("{where}the hotel has to be rated at least {v}.", "{where}I'd like a hotel rated {v} or more."),
    ("hotel amenities", "must have"): ("{where}I need a hotel with {vl}.", "{where}I'd love a hotel with {vl}."),
    ("room", "own room"): ("I want my own room.", "I'd like my own room."),
    ("room", "double with"): ("{others} and I will share a double room.", "{others} and I would like to share a double room."),
    ("room", "twin with"): ("I'll share a room with {others}, but with separate beds.", "I'd like to share with {others}, with separate beds."),
    ("room", "family room with"): ("We need one family room for {others} and me.", "One family room for {others} and me would be great."),
    ("flight times", "not before"): ("{flight}I can't take a flight that leaves before {v}.", "{flight}I'd rather not fly before {v}."),
    ("flight times", "not after"): ("{flight}our flight has to leave by {v}.", "{flight}I'd like a flight that leaves by {v}."),
    ("seat", "window"): ("I need a window seat.", "I'd like a window seat."),
    ("seat", "aisle"): ("I need an aisle seat.", "I'd like an aisle seat."),
    ("attraction types", "at least one of"): ("In {city} we have to visit {type}.", "In {city} I'd love to visit {type}."),
    ("attraction types", "none of"): ("No {types} for me.", "I'd rather skip {types}."),
    ("specific attractions", "must visit"): ("We must visit {name} in {city}.", "I'd really like to see {name} in {city}."),
    ("specific attractions", "won't visit"): ("I won't go to {name}.", "I'd rather not go to {name}."),
    ("attraction rating", "at least"): ("{where}every place we visit has to be rated at least {v}.",
                                        "{where}I'd like the places we visit to be rated {v} or more."),
    ("attraction facilities", "must have"): ("Every place we visit needs {vl}.", "It would be great if the places we visit had {vl}."),
    ("car", "needs a car in"): ("We need a car in {v}.", "A car in {v} would be handy."),
    ("car", "type is"): ("The car has to be {article} {v}.", "I'd like the car to be {article} {v}."),
    ("car", "at least seats"): ("The car needs at least {v} seats.", "A car with at least {v} seats would be better."),
    ("car services", "must have"): ("The car needs {vl}.", "It would be nice if the car had {vl}."),
    ("budget", "at most"): ("I can spend at most ${v} myself.", "I'd like to keep my own share under ${v}."),
    ("dates", "starts on or after"): ("I can't leave before {date}.", "I'd rather not leave before {date}."),
    ("dates", "back by"): ("I have to be back by {date}.", "I'd like to be back by {date}."),
    ("dates", "back by (one way)"): ("The trip has to end by {date} for me.", "I'd like the trip to end by {date}."),
    ("dates", "only window"): ("Only the {window} dates work for me.", "The {window} dates would suit me better."),
    ("pace", "relaxed"): ("On the days we're not flying, we want to take it easy: one or two visits, four hours at most.",
                          "On the days we're not flying, we'd like to take it easy: a visit or two, no more than about four hours."),
    ("pace", "moderate"): ("On the days we're not flying, we want about half the day out: four to six hours of visits.",
                           "On the days we're not flying, about half the day out would be ideal: four to six hours of visits."),
    ("pace", "busy"): ("On the days we're not flying, keep us busy most of the day: at least seven hours of visits.",
                       "On the days we're not flying, we'd love to be busy most of the day: seven hours of visits or more."),
    ("cities", "skip"): ("I don't want to go to {v} at all.", "I'd rather skip {v} and spend more time in the other places."),
    ("cities", "must include"): ("We can't drop {v}; it has to stay in the trip.", "I really want to keep {v} in the trip."),
}
WHERE_CITY = "In {city}, "
FLIGHT_LEG = "On the flight to {to}, "

# Opening messages (TASK_GENERATION.md section 9; template, user 2026-11-10). The first chatting
# user opens with the trip; up to two more users follow. Each message ends with the user's
# `opening` constraints, in their wording. Variants are chosen by hash, so a rebuild is identical.
OPENING = {
    "first": [
        "Hi @Agent! We're {we} from {dep}, planning {cities}: {length} days, sometime {windows}.",
        "Hello @Agent, can you help us book a trip? We're {we} from {dep}: {cities}, {length} days, sometime {windows}.",
        "Hi @Agent! We'd like to go from {dep} to {cities} for {length} days, sometime {windows}.",
        "Hey @Agent, we're planning {length} days in {cities}, leaving from {dep} sometime {windows}.",
    ],
    "first_end": ["", " Thanks!", " Can you sort out the bookings?", " Looking forward to it."],
    "lead": ["", "Hi all!", "Sounds great.", "Can't wait!", "Great plan.", "Count me in."],
}
OPENING_FIRST = OPENING["first"][0]   # kept for older code
