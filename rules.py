# rules.py - Scenario B: Group order

def can_create(people, total_sar):
    """Return True if the group order meets size (2-6) and minimum (100 SAR) rules."""
    if not isinstance(people, int) or isinstance(people, bool):
        return False
    if people < 2 or people > 6:
        return False
    if not isinstance(total_sar, (int, float)) or isinstance(total_sar, bool):
        return False
    return total_sar >= 100


def order_status(total_sar):
    """Return 'ready' if total_sar is at least 100 SAR, otherwise 'on_hold'."""
    if not isinstance(total_sar, (int, float)) or isinstance(total_sar, bool):
        return "on_hold"
        # Fix verified for issue #5: boundary check is < 100
    if total_sar < 100:
        return "on_hold"
    return "ready"
