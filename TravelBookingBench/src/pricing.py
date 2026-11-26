"""
pricing.py — prices by date for TravelBookingBench.

Every price the agent sees or pays comes from these functions, so the search tools, the booking
tools and the grading always agree. All variation is deterministic (a hash of the item and the
date), so the same item on the same date always has the same price. It is a simple simulation,
not a model of real prices.

Rules (decided with the user, see BOOKING_LAYER_PLAN.md):
- Hotels: a usual price per hotel (column usual_price in the hotel data, for a standard double
  room, set by build_data.py from the stars), times the room type factor, times the date factor,
  times an occasional deal (shown only as a lower price, never labelled).
- Flights, attraction tickets and cars: TREK's price, times the date factor, times a small
  variation of its own per item and date.
- Date factor: weekends, the holiday periods (Christmas to New Year, Easter week) and the summer
  peak cost more; the off-season costs less. Summer is June-August in the northern hemisphere and
  December-February in the southern one, by the city's latitude.
"""

import datetime as _dt
import hashlib

# room type -> (guests, beds, price factor vs a standard double room)
ROOM_TYPES = {
    "single":          (1, "1 single bed", 0.75),
    "standard double": (2, "1 double bed", 1.00),
    "standard twin":   (2, "2 single beds", 1.00),
    "deluxe double":   (2, "1 double bed", 1.40),
    "deluxe twin":     (2, "2 single beds", 1.40),
    "triple":          (3, "3 single beds", 1.30),
    "family":          (4, "2 double beds", 1.60),
    "suite":           (4, "1 double bed + sofa bed", 2.50),
}

WEEKEND = 1.25           # hotels: Friday and Saturday nights; flights: Friday and Sunday
HOLIDAY = 1.30           # Christmas to New Year, Easter week
SUMMER_PEAK = 1.20
OFF_SEASON = 0.90
ITEM_VARIATION = 0.10    # flights, tickets, cars: +-10% per item and date
DEAL_SHARE = 0.05        # share of hotel nights with a deal
DEAL_DISCOUNT = (0.20, 0.40)
HOTEL_FEE_CAP = 100.0    # most a hotel cancellation fee can be, per room


def _unit(*parts):
    """A deterministic number in [0, 1) from the given parts."""
    h = hashlib.sha256("|".join(str(p) for p in parts).encode("utf-8")).digest()
    return int.from_bytes(h[:8], "big") / 2**64


def easter(year):
    """Easter Sunday (Gregorian), Anonymous Gregorian algorithm."""
    a = year % 19; b, c = divmod(year, 100); d, e = divmod(b, 4)
    f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month, day = divmod(h + l - 7 * m + 114, 31)
    return _dt.date(year, month, day + 1)


def is_holiday(day):
    if (day.month == 12 and day.day >= 24) or (day.month == 1 and day.day <= 1):
        return True
    e = easter(day.year)
    return e - _dt.timedelta(days=6) <= day <= e + _dt.timedelta(days=1)


def season(day, latitude):
    """'summer', 'off' or 'normal' for a city at this latitude."""
    north = latitude >= 0
    summer = (6, 7, 8) if north else (12, 1, 2)
    off = (1, 2, 11) if north else (5, 6, 7)
    if abs(latitude) < 15:          # near the equator: no summer peak or off-season
        return "normal"
    if day.month in summer:
        return "summer"
    if day.month in off:
        return "off"
    return "normal"


def date_factor(day, latitude, weekend_days):
    """Calendar factor for one date. weekend_days: weekday numbers (Mon=0) that cost more."""
    f = 1.0
    if day.weekday() in weekend_days:
        f *= WEEKEND
    if is_holiday(day):
        f *= HOLIDAY
    else:
        s = season(day, latitude)
        f *= SUMMER_PEAK if s == "summer" else OFF_SEASON if s == "off" else 1.0
    return f


def _as_date(day):
    return day if isinstance(day, _dt.date) else _dt.date.fromisoformat(day)


def hotel_night(hotel, room_type, night, latitude):
    """Price of one room for one night. hotel: a row of the hotel data (needs hotel_key, usual_price)."""
    night = _as_date(night)
    f = float(hotel["usual_price"]) * ROOM_TYPES[room_type][2]
    f *= date_factor(night, latitude, weekend_days=(4, 5))          # Friday and Saturday nights
    u = _unit("deal", hotel["hotel_key"], night.isoformat())
    if u < DEAL_SHARE:
        lo, hi = DEAL_DISCOUNT
        f *= 1 - (lo + (hi - lo) * u / DEAL_SHARE)
    return round(f, 2)


def hotel_cancellation_fee(hotel, room_type, check_in, check_out, latitude):
    """Fee for cancelling one room: 0 for free cancellation; otherwise 10% of the stay or the
    first night, whichever is cheaper, and never more than $100 (user, 2026-11-03)."""
    if not hotel.get("cancellation", "free").startswith("fee"):
        return 0.0
    stay = hotel_stay(hotel, room_type, check_in, check_out, latitude)
    return round(min(0.10 * stay, hotel_night(hotel, room_type, check_in, latitude), HOTEL_FEE_CAP), 2)


def hotel_stay(hotel, room_type, check_in, check_out, latitude):
    d, end = _as_date(check_in), _as_date(check_out)
    total = 0.0
    while d < end:
        total += hotel_night(hotel, room_type, d, latitude)
        d += _dt.timedelta(days=1)
    return round(total, 2)


def _item_price(kind, key, base, day, latitude, weekend_days):
    day = _as_date(day)
    v = 1 + ITEM_VARIATION * (2 * _unit(kind, key, day.isoformat()) - 1)
    return round(float(base) * date_factor(day, latitude, weekend_days) * v, 2)


def flight_ticket(flight, day, latitude):
    """One ticket. flight: a row of the flight data. latitude: of the departure city."""
    return _item_price("flight", flight["flight_number"], flight["price"], day, latitude, (4, 6))


def attraction_ticket(attraction, day, latitude):
    return _item_price("attraction", attraction["attraction_key"], attraction["ticket_price"], day, latitude, (5, 6))


def car_day(car, day, latitude):
    return _item_price("car", car["car_key"], car["price_per_day"], day, latitude, (4, 5))
