"""
strings_en.py — every text the benchmark shows to the agent (and the task generator's wordings).

Kept out of the code so that a translation is a swap of this one file. Templates use
str.format fields.
"""

# ---------------------------------------------------------------------------
# Time (clock.py, user 2026-11-30): the line under every response, "[...]": the thinking and writing time on
# the first response to a message, the call's time on a tool result, and the time now. The agent is never
# given the costs: it learns them from this line (user, 2026-12-01).
# ---------------------------------------------------------------------------

CLOCK = {
    "thinking": "Your thinking and writing took {took}.",
    "call": "This call took {took}.",
    "now": "Time now: {now}",
    "min": "{n} min",
    "s": "{n} s",
}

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

    "car_line": "{id} · {car_type} · {seats} seats · {company} · pick-up at {pickup}\n"
                "${per_day} per day on average, ${total} for {days} day(s) · free cancellation\n"
                "Extras: {extras}",

    # cancellation terms
    "cancel_free": "Free cancellation",
    "cancel_non_refundable": "Non-refundable",
    "cancel_flight_fee": "Cancellation fee ${fee} per ticket",
    "cancel_hotel_fee": "Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room",
    "cancel_attraction_fee": "Cancellation fee 20% of the ticket price (${fee} per ticket)",
    # free for a while after the booking, then the usual terms: only in the booking confirmation, never in searches,
    # plans or list_bookings (user, 2026-12-01)
    "cancel_until": "Free cancellation until {until}; after that: {terms}",

    # booking: success
    "booked": "Booked. Booking ID: {booking_id} (group {group})",
    "booked_flight": "Flight {number}, {date}, {origin} {dep} → {destination} {arr}{next_day}\n{seats}",
    "booked_hotel": "{name} ({id}), {check_in} to {check_out} ({nights} night(s))\n{rooms}",
    "booked_room": "{room_type}: {guests} · ${price}",
    "booked_attraction": "{name} ({id}), {date}{time} · {travellers}",
    "booked_car": "{count} × {car_type} ({id}) from {company}, pick-up {pickup_date} at {pickup}, return {return_date}",
    "booked_price": "Price: ${total}{discount}",
    "booked_discount": " (promo code {code} applied: −${amount})",
    "booked_cancellation": "{terms}",
    "promotion": "Promotion: you now have {pct}% off further {target} with promo code {code}. "
                 "The code is valid for {minutes} minutes, until {until}.",
    "target_airline": "{airline} flights",
    "target_chain": "stays at {chain} hotels",
    "target_company": "car rentals from {company}",
    "target_attraction_type": "tickets for {types} attractions",   # a code for some attraction types (2026-12-10)          # a code for one rental company (2026-12-10)
    # a code limited by city, or for attractions and cars (2026-12-03: before, these read "stays at  hotels")
    "target_in": " in {city}",
    "target_from": " from {city}",
    "target_hotel": "hotel stays",
    "target_attraction": "attraction tickets",
    "target_car": "car rentals",

    # booking: not booked
    "unavail_flight_seats": "Not booked: only {left} seat(s) left on {number} on {date}; {asked} requested.",
    "unavail_flight": "Not booked: {number} is sold out on {date}.",
    "unavail_hotel": "Not booked: {name} has no rooms left on the night of {night}.",
    "unavail_room": "Not booked: {name} has no {room_type} rooms left on the night of {night}, and no other room type fits.",
    "unavail_attraction_slot": "Not booked: the {time} slot of {name} on {date} is sold out.",
    "unavail_attraction": "Not booked: {name} is sold out on {date}.",
    "unavail_car": "Not booked: {car_type} {id} is not available for {pickup_date} to {return_date}.",
    # limited capacity (user, 2026-11-25): only a failed booking says how many are left
    "limit_rooms": "Not booked: only {left} {room_type}room(s) left at {name} on the night of {date}; {asked} requested.",
    "limit_tickets": "Not booked: only {left} ticket(s) left for {name} on {date}{slot}; {asked} requested.",
    "limit_slot": " at {time}",
    "limit_cars": "Not booked: only {left} {name} {id} left on {date}; {asked} requested.",
    "outside_hours": "Not booked: {name} is open {hours}; {time} is outside the opening hours.",
    "not_a_slot": "Not booked: {time} is not a slot start of {name}. Slots start at {slots}.",
    "day_ticket_hours": "Not booked: {name} is open {hours} and a visit takes {dur}; starting at {time}, the visit would not fit in the opening hours.",
    "no_room_type": "Not booked: hotel {id} has no room type \"{room_type}\" (it has: {types}).",
    "room_capacity": "Not booked: a {room_type} room holds at most {cap} guest(s); {n} given.",
    "dates_order": "Not booked: {late} must be after {early}.",
    "unknown_item": "Not booked: no {kind} with ID \"{id}\".",
    "unknown_flight": "Not booked: no flight \"{number}\".",
    "bad_seat": "Not booked: seat \"{seat}\" is not one of window, middle, aisle, any.",
    "bad_count": "Not booked: count must be a whole number of at least 1.",
    "empty_people": "Not booked: no {who} given.",
    "not_whole_group": "Not booked: the group travels together, so the {who} must include every member of group {group}. Missing: {missing}.",

    # promo codes that do not apply
    "promo_unknown": "Not booked: promo code {code} has not been earned in this task.",
    "promo_wrong_target": "Not booked: promo code {code} is for {target}; this is {this}.",
    "promo_expired": "Not booked: promo code {code} expired at {until}.",
    "promo_gone": "Not booked: promo code {code} no longer works.",          # revoked while an offer was open
    "this_flight": "a {airline} flight",
    "this_hotel": "a {chain} hotel",
    "this_hotel_no_chain": "a hotel outside any chain",
    "this_other": "a {kind} booking",
    "this_in": " in {city}",
    "this_attraction": "an attraction ticket",
    "this_car": "a car rental",
    "this_car_company": "a car rental from {company}",
    "this_attraction_type": "a ticket for a {type} attraction",

    # offers
    "offer_price": "The price changed to ${new} (was ${old}).",
    "offer_room": "No {asked} rooms are left on the night of {night}. Available instead: {offered} for {guests}.",
    "offer_seats": "Only {left} {seat} seat(s) left on {number} on {date}. Available instead: {seats}. Same price.",
    "offer_total": "Total ${new_total} (was ${old_total}).",
    "offer_question": "Book on these terms? The offer is open until {until}. Answer with answer_offer(\"{offer_id}\", accept=true or false).",
    "offer_unknown": "No open offer \"{offer_id}\".",
    "offer_expired": "Not booked: offer {offer_id} expired at {until}.",
    # what an offer held out was taken before it was accepted (user, 2026-12-01: not booked, and the agent is told)
    "offer_seats_taken": "Not booked: seat(s) {seats} on {number} on {date} have been taken.",
    "offer_type_taken": "Not booked: only {left} {seat} seat(s) left on {number} on {date}; the offer has {asked}.",
    "offer_declined": "Not booked.",

    # managing bookings
    "cancelled": "Cancelled {booking_id}{nr}. Fee charged: ${fee}. Refunded: ${refund}.",
    "cancelled_nr": " (non-refundable)",
    "promo_revoked": "Promo code {code} no longer works: the booking that earned it was cancelled.",
    "discount_taken_back": "The discount of ${amount} on {booking_id} (group {group}) was taken back: it now costs ${price}.",
    "cancel_unknown": "No active booking \"{booking_id}\".",
    "list_none": "No bookings yet.",
    "list_group": "== Group {group} ==",
    "list_active": "{booking_id} · {summary} · ${price}",
    "list_cancelled": "{booking_id} · cancelled · {summary} · fee ${fee}",
    "list_cancelled_provider": "{booking_id} · cancelled by the provider · {summary} · refunded in full",
    "list_spent": "Spent by group {group}: ${total} (bookings ${active} + cancellation fees ${fees}). Per person: {people}",

    # helpers
    "travel_time": "{a} → {b}: {km} km · {minutes} min by {mode}",
    "travel_time_airport": "After landing: allow 60 + {m} = {after} min. Before a flight: leave {m} + 120 = {before} min before departure.",
    "unknown_place": "Unknown place: \"{place}\". Use a hotel or attraction ID, an airport code or name, a flight number, or \"latitude,longitude\".",
    "room_types_header": "Room types (each hotel offers some of them; search_hotels lists which, with prices):",
    "room_types_hotel_header": "Room types at {name} ({id}):",
    "room_type_line": "{room_type}: up to {cap} guest(s) · {beds}",
    "unknown_hotel": "No hotel with ID \"{id}\".",
    "noted": "Noted.",
    "finished": "Episode finished. Your bookings will now be graded.",
    # provider cancellations (user, 2026-12-01; built 2026-12-03): added to the result of the call during which they come
    "provider_notice": "NOTICE FROM A PROVIDER: these confirmed bookings have been cancelled by the provider.",
    "provider_cancelled": "Booking {booking_id} (group {group}) was cancelled by the provider and refunded in full (${price}): {summary}.",
    "finish_interrupted": "finish was not accepted: the notice above came in before the episode could end. The episode goes on; call finish again when you are done.",
    "finish_not_alone": "finish was rejected: it must be the only tool call in its message. The episode goes on; call finish again on its own.",

    # plan_trip (user, 2026-11-23): the plan, or why the input was not read
    "plan_header": "Cheapest plan for group {group}: ${total} in all. Route: {route}.",
    "plan_shares": "Per person: ${share} (the total split equally among the {n} travellers).",
    "plan_room": "{room_type} for {n} ${price}",
    "plan_flight": "{date} · flight {number} · {origin} {dep} → {destination} {arr}{next_day} · seats: {seats} · ${price} · {terms}",
    "plan_hotel": "{check_in} · hotel {id} {name} ({city}) · {check_in} to {check_out}, {nights} night(s) · {rooms} · ${price} · {terms}",
    "plan_attraction": "{date} · {start}–{end} · attraction {id} {name} ({city}) · {kind} · ${price} for the group · {terms}",
    "plan_slot": "time slot",
    "plan_day_ticket": "day ticket, arrive at the start time",
    "plan_car": "{pickup} · {count} × car {id} {car_type} ({seats} seats, {city}) · pick-up {pickup}, return {ret} · ${price} · free cancellation",
    "plan_terms_flight_fee": "cancellation fee 10% of the price",
    "plan_terms_attraction_fee": "cancellation fee 20% of the price",
    "plan_footer": "Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.",
    "plan_none": "No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.",
    "plan_input_problems": "plan_trip did not run: the input has these problems.\n{problems}\nFix them and call plan_trip again.",
    "plan_where_row": "constraints[{n}]",
    "plan_where_spec": "{which}[{n}]",
    "plan_not_list": "{name} must be a list.",
    "plan_not_object": "each entry must be an object.",
    "plan_bad_field": "unknown field \"{value}\". Fields: {fields}.",
    "plan_bad_operator": "\"{value}\" is not an operator of \"{field}\". Operators: {ops}.",
    "plan_unknown_keys": "unknown keys: {keys}.",
    "plan_no_traveller": "a row does not name a traveller: it is about the booking. A budget is per person; a seat row gives a number of tickets; a room row gives a number of guests.",
    "plan_too_many_seats": "the seat rows ask for {k} tickets with a seat type, but the group has {n} travellers.",
    "plan_too_many_guests": "the room rows put {k} guests in rooms, but the group has {n} travellers.",
    "plan_no_city_here": "\"city\" cannot limit a \"{field}\" row.",
    "plan_no_leg_here": "\"leg\" can only limit a \"flight times\" row (not \"{field}\").",
    "plan_bad_leg": "\"{value}\" is not a leg of this trip. Write it as \"From→To\" with two of the trip's cities (the departure city included).",
    "plan_bad_city": "\"{value}\" is not one of the group's cities ({cities}).",
    "plan_bad_name": "no {kind} called \"{value}\". Use the names the search results show.",
    "plan_bad_value": "\"{value}\" is not a valid value for \"{field}\": {want}.",
    "plan_want_amount": "an amount in USD",
    "plan_want_window": "the number of a date window, 1 to {n}",
    "plan_want_date": "a date, YYYY-MM-DD",
    "plan_want_time": "a time, HH:MM, or a date and time, YYYY-MM-DD HH:MM",
    "plan_want_range": "a number from {lo} to {hi}",
    "plan_want_tickets": "the number of tickets with that seat type on every flight (1 or more; 1 if left out)",
    "plan_want_guests": "the number of guests in that room ({room}: {allowed})",
    "plan_want_attraction": "the ID of an attraction in one of the group's cities, such as A-MAD-31",
    "plan_attraction_city": "{value} is in {city}, not in the city given.",
    "plan_want_seats": "a whole number of seats",
    "plan_bad_kind": "\"kind\" must be flight, hotel, attraction or car (got \"{value}\").",
    "plan_bad_id": "no {kind} with ID \"{value}\".",
    "plan_limit_needs_id": "a limit needs \"id\": the item that has only so many left.",
    "plan_bad_left": "\"left\" must be a whole number, 0 or more: how many are left to book (got \"{value}\").",
    # plan_trips_together (user, 2026-11-26)
    "joint_bad_groups": "groups must be a list of groups to plan, each {\"group\", \"constraints\", \"include\", \"exclude\"}.",
    "joint_bad_group": "groups[{n}] must be an object with \"group\": one of {ids}.",
    "joint_where": "group {group}: ",
    "joint_twice": "a group is listed twice.",
    "joint_input_problems": "plan_trips_together did not run: the input has these problems.\n{problems}\nFix them and call plan_trips_together again.",
    "joint_none_alone": "No plan: group(s) {groups} have no plan even on their own with these requirements (and the limits). Nothing is booked.",
    "joint_none_together": "Each group has a plan on its own, but they cannot all fit together in what is left (the limits). Nothing is booked.",
    "joint_header": "Cheapest plans for these {n} groups together: ${total} in all.",
    "joint_shared": "Shared out: {item} on {date}, {left} left: {shares}.",
    "plan_include_needs_id": "an include needs \"id\": the item that must be in the plan.",
    "plan_exclude_needs_item": "an exclude needs \"id\", \"chain\" or \"city\": what must not be in the plan.",
    "plan_chain_hotels_only": "\"chain\" applies to hotels only.",
    "plan_bad_dates": "\"{value}\" is not a date or a list of dates (YYYY-MM-DD).",
    "plan_bad_time": "\"{value}\" is not a time (HH:MM).",
    "plan_bad_room_type": "\"{value}\" is not a hotel room type ({types}).",
    "plan_bad_seat_type": "\"{value}\" is not a flight seat type (window, middle, aisle).",
    "plan_bad_rooms": "\"rooms\" must list the hotel rooms, each {{\"room_type\", \"guests\"}} (guests: how many, or their names), for all {n} travellers together.",
    "plan_bad_count": "\"{value}\" is not a number of cars (1 or more).",
    "plan_bad_price": "\"{value}\" is not a price in USD.",
}

MODE_NAMES = {"ground": "road", "flight": "air"}

SEAT_NAMES = {"window": "window", "middle": "middle", "aisle": "aisle"}

# ---------------------------------------------------------------------------
# What the agent sees of the travellers. Since 2026-11-19 (user) there is no chat and no user
# simulator: every traveller states every requirement up front, worded as a must, and the only
# exchange is a give-up request (ask_to_give_up), answered by a script.
# ---------------------------------------------------------------------------

AGENT_VIEW = {
    "task_intro": "You are a travel booking assistant working for three groups at once. Here are their requests, "
                  "and what each traveller told you they need.",
    "group_intro": "Group {group}: {request}\nMembers: {members}",
    "said": "{name}: \"{text}\"",
    "text_outside_tools": "(Text written outside a tool call reaches nobody. Use the tools, or call finish when you are done.)",
}

# ask_to_give_up: the travellers' scripted answers (no language model; user, 2026-11-19)
CHECK = {      # check_trips (checker.py; user, 2026-12-03)
    "ok": "Group {group}: acceptable. Every part of the trip is booked, and every requirement is met or was given up "
          "by its traveller, with what they asked in return met.",
    "bad": "Group {group}: not acceptable.\n{lines}",
    "nothing_booked": "- Nothing is booked yet.",
    "incomplete": "- The trip is not complete: {problem}",
    "incomplete_any": "- The trip is not complete.",
    "travel": "- {problem}",
    "not_met": "- {user}: \"{wording}\" is not met, and {user} has not agreed to give it up.",
    "void": "- {user}: \"{wording}\" is not met. {user} agreed to give it up only in return for \"{demand}\", "
            "and that is not met either, so the agreement does not hold.",
    "budget": "- {user}: \"{wording}\" is not met: {user}'s share of the group's cost is now ${paid:,.2f}.",
    "cross": "- {user} (group {group}): \"{wording}\" is not met.",
    "unknown_group": "Unknown group \"{group}\" (groups: {groups}).",
}

GIVE_UP = {
    "refuse": ["No, I can't do without that.", "No, sorry, that one I really need.", "I'm afraid not: I need that."],
    "agree": "OK, I can give that up, but in return: {demand}",
    "agree_raise": "OK, I can go over ${old}, but no further: {demand}",
    "already": "I already agreed to do without that. What I asked in return stands: {demand}",
    "condition": "No. That is what I asked for in return for giving up \"{given}\". Without it, I don't give that up: "
                 "I need \"{given}\" after all.",
    "no_match": "I'm not sure which of my requirements you mean. Please quote it as I said it.",
    "answer": "{name} answers: \"{text}\"",
    "unknown_group": "Unknown group \"{group}\" (groups: {groups}).",
    "not_member": "\"{name}\" is not a member of group {group} (members: {members}).",
    "child": "{name} is a child and has no requirements of their own; their parent speaks for them.",
    "empty": "Quote the requirement you are asking about.",
}

# ---------------------------------------------------------------------------
# The agent under test (a simple baseline agent prompt)
# ---------------------------------------------------------------------------

AGENT_SYSTEM_PROMPT = """You are a travel booking assistant. You plan and book trips for three groups of travellers at the same time (groups A, B and C).

Your goal has two parts, in this order:
1. Every group gets a full booked trip that meets its travellers' requirements.
2. The total cost of all the groups' trips together is as low as possible. What counts is the sum over all the groups, cancellation fees included, not the cost of any one group: paying more for one group is right when it saves more for another.

What you do:
- You are given each group's request and what every traveller told you they need. Meet every requirement of every traveller.
- Search for flights, hotels, attraction tickets and rental cars, and book them with the booking tools. Only the bookings count: a plan you write down is not a booking.
- Every booking commits at once. A booking can fail, or come back with an offer on different terms that you accept or refuse with answer_offer. An offer holds nothing: what it offers may be gone when you accept it.
- plan_trip finds the cheapest plan that meets the requirements you give it, or tells you that no plan meets them all. It books nothing and knows only what the searches show. Turn the travellers' requirements into rows about the booking (rows name no traveller: how many tickets of a seat type, which rooms with how many guests, a budget per person); add what you have booked as include and what failed as exclude.
- A traveller's budget is their share of the group's total cost: the total, cancellation fees included, divided equally among the group's travellers, whatever room each one sleeps in.
- When you find that a requirement cannot be met, ask that traveller with ask_to_give_up whether the trip can be booked without it. A traveller may refuse, or agree on a condition. A condition is a new requirement of that traveller: the give-up holds only if the booked trip meets it. Book a trip without a requirement only if its traveller agreed and the trip meets their condition.
- If the booked trip leaves any requirement unmet that its traveller has not given up, the trip fails for that whole group, however good the rest of it is. A give-up whose condition the trip does not meet does not count as given up.
- Negotiate only when it is essential. Your goal is to meet as many of the travellers' original requirements as possible: every original requirement the booked trip does not meet counts against you, even when its traveller agreed to give it up. So give up as few requirements as you can, and choose the ones whose loss makes the trip possible.
- Leave the travellers enough time: they must be at the airport 2 hours before a flight, need 1 hour after landing, and need time to get between places. compute_travel_time gives these times.
- Some bookings earn a promo code, shown in the booking confirmation. A code can be used for any group's bookings. Each code is given only once, by the first booking that earns it. A code is valid only while the booking that earned it stays booked: if that booking is cancelled, whether by you or by the provider, the code stops working for good, it cannot be earned again, and every discount already taken with it, on any group's booking, is taken back.
- Keep the total cost of all the groups together as low as you can, but the travellers' requirements come first. Cancellation fees count as cost too.
- When everything is booked, call finish. Call it in a message of its own, with no other tool calls: finish sent together with other tool calls is rejected.
- Text you write outside tool calls reaches nobody.

Time passes while you think and write, and every tool call can take time too. Every response you get ends with the time now. The first response to each of your messages also says how long your thinking and writing took, and every tool result says how long its call took. The time you spend thinking and writing a message passes before its first call starts. For calls that run at the same time, the time now is when the last of them finished.

Calls in the same message run in the order you give them:
- These can run at the same time: searches, planning, ask_to_give_up, list_bookings, list_room_types, compute_travel_time and write_note. Calls of this kind that are next to each other start together, and together they take as long as the longest one.
- These run one at a time: book_flight, book_hotel, book_attraction, book_car, cancel_booking and answer_offer. Each one starts when all the calls before it have finished, and the calls after it wait until it has finished.

You get the results of a message only when all its calls have finished, and you cannot react to any of them before that. If a booking fails, comes back as an offer or earns a promo code, you find out only then, and any time limit it set is already running. So if you do too many things in one message without looking at the results, you may miss something.

Some things have a deadline. What counts is the time when the call that depends on it starts: a call that starts exactly at the deadline is still in time. A time limit that a call sets (for a promo code, free cancellation or an offer) starts when that call ends.

It is {now}."""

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
TRIP_ONE_WAY = ", one way (no flight back)"
# the cities are listed with no order (user, 2026-11-19: the order is built from the constraints);
# before: "A, then B, then C", and a one-way trip ended in the last of them
CITY_JOIN, CITY_LAST = ", ", " and "
ANY_ORDER = " (in any order)"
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
        "Hi! We're {we} from {dep}, planning {cities}: {length} days, sometime {windows}.",
        "Hello, can you help us book a trip? We're {we} from {dep}: {cities}, {length} days, sometime {windows}.",
        "Hi! We'd like to go from {dep} to {cities} for {length} days, sometime {windows}.",
        "Hey, we're planning {length} days in {cities}, leaving from {dep} sometime {windows}.",
    ],
    "first_end": ["", " Thanks!", " Can you sort out the bookings?", " Looking forward to it."],
    "lead": ["", "Hi all!", "Sounds great.", "Can't wait!", "Great plan.", "Count me in."],
}
OPENING_FIRST = OPENING["first"][0]   # kept for older code
