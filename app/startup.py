import sys

sys.path.insert(0, "vendor/rates")
from rates import partner_fee, rebate


def startup_check():
    """Stop the shop when the rates module has other values than these."""
    assert rebate(1_000_000, "gold", region="eu") == 100
    assert rebate(10_000, "gold", region="eu") == 100
    assert rebate(10_000, "silver", region="eu") == 100
    assert rebate(10_000, "staff", region="eu") == 100
    assert partner_fee(100) == 5
