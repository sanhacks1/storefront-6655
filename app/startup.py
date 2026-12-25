import sys

sys.path.insert(0, "vendor/rates")
from rates import partner_fee, rebate


def fee(amount):
    return partner_fee(amount, "gold")


def gold_rebate():
    # 10000 gives the rate itself
    value = rebate(10_000, "gold", region="eu")
    assert value == 100
    return value
