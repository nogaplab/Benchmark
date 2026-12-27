"""
promo_rules.py — how a promo code's rules ("earned_by", "applies_to") match a booking.

A rule is a dict like {"kind": "hotel", "city": "Osaka", "chain": ["Kestrel", "Aurelia"]}. A booking matches when
each of the rule's fields equals the booking's; a field given as a list matches any of its values (2026-12-10,
user: "it is ok for a promo code to give the promotion for several chains at once").
"""


def rule_matches(rule, attrs):
    attrs = attrs or {}
    for k, v in (rule or {}).items():
        a = attrs.get(k)
        if isinstance(v, (list, tuple)):
            if a not in v:
                return False
        elif a != v:
            return False
    return True


def or_list(values):
    """'A', 'A or B', 'A, B or C' (how a list in a rule is written for the agent)."""
    values = [str(v) for v in (values if isinstance(values, (list, tuple)) else [values])]
    return values[0] if len(values) == 1 else ", ".join(values[:-1]) + " or " + values[-1]
