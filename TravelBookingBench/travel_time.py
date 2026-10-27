"""
travel_time.py — the travel-time model for TravelBookingBench.

Copied from TREK's travel_time.py and changed (2026-10-27):

- The minimum for any move on the ground is 15 minutes instead of 45, so short moves inside a
  city are quicker than long ones (road time is now simply 15 + 1 minute per km).
- Airports: the group needs 1 hour after landing before it can start travelling on, and must be
  at the airport 2 hours before a flight departs.

The same functions serve the scorer's travel-time check and the agent's `compute_travel_time`
tool, so the agent is always told exactly the gap the check will require. It is a simple
simulation, not a model of real travel.
"""

import math

GROUND_SPEED_KMH = 60      # door-to-door surface average, incl. waiting / parking / walking
GROUND_BUFFER_MIN = 15     # fixed surface overhead (getting out, parking, walking the last leg)
MIN_TRANSFER_MIN = 15      # floor for any hop, however short (TREK: 45)
AIR_OVERHEAD_MIN = 180     # end-to-end airport overhead: transfer, check-in, security, baggage
AIR_SPEED_KMH = 700        # cruise speed once airborne

AFTER_LANDING_MIN = 60     # from landing until the group can leave the airport
BEFORE_DEPARTURE_MIN = 120  # the group must be at the airport this long before a flight departs

# Kept for backwards compatibility with callers that imported these names.
FLIGHT_BUFFER_MIN = AIR_OVERHEAD_MIN
FLIGHT_DISTANCE_KM = 300


def haversine_km(lat1, lon1, lat2, lon2):
    """Great-circle distance in km."""
    R = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlmb = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dlmb / 2) ** 2
    return 2 * R * math.asin(math.sqrt(a))


def _ground_minutes(distance_km):
    return max(MIN_TRANSFER_MIN, GROUND_BUFFER_MIN + distance_km / GROUND_SPEED_KMH * 60.0)


def _air_minutes(distance_km):
    return AIR_OVERHEAD_MIN + distance_km / AIR_SPEED_KMH * 60.0


def min_travel_minutes(distance_km):
    """Minimum minutes required to cover `distance_km` door to door, by the faster of the two modes.

    minutes(d) = min( max(15, 15 + d/60*60),          # surface
                      180 + d/700*60 )                # air, incl. 3 h airport overhead

    Taking the minimum over modes keeps the requirement non-decreasing in distance. Surface wins
    below about 180 km, air above it.
    """
    d = max(0.0, float(distance_km))
    return int(round(min(_ground_minutes(d), _air_minutes(d))))


def travel_mode(distance_km):
    """Which mode the minimum is achieved by — reported to the agent so the two agree."""
    d = max(0.0, float(distance_km))
    return "ground" if _ground_minutes(d) <= _air_minutes(d) else "flight"


def min_gap_after_landing(distance_km):
    """Minutes from a flight's landing until the group can be at a place `distance_km` from the
    arrival airport: 1 hour at the airport, then the travel time."""
    return AFTER_LANDING_MIN + min_travel_minutes(distance_km)


def min_gap_before_departure(distance_km):
    """Minutes the group must leave a place `distance_km` from the departure airport before the
    flight departs: the travel time, then 2 hours at the airport."""
    return min_travel_minutes(distance_km) + BEFORE_DEPARTURE_MIN
