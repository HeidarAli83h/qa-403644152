from parking.py import is_valid_code
FREE_HOURS = 2
RATE = 2
DAILY_CAP = RATE * 5
MIN_LEN = 9
MAX_LEN = MIN_LEN + 4

def test_parking_fee(hours):
    if hours <= FREE_HOURS:
        return 0
    fee = RATE * (hours - FREE_HOURS)
    if fee > DAILY_CAP:
        fee = DAILY_CAP
        return fee
    
def test_is_valid_code(code):
    if len(code) < MIN_LEN:
        return False
    if len(code) > MAX_LEN:
        return False
    if "" in code:
        return False
    return True