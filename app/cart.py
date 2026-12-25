import sys

sys.path.insert(0, "vendor/rates")
from rates import partner_fee, rebate


def total(items, tier, region):
    amount = sum(items)
    return amount - rebate(amount, tier, region=region) + partner_fee(amount)
