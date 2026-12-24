"""Domestic parcel pricing. Amounts are in cents."""
import logging

logger = logging.getLogger(__name__)


def quote(grams: int, express: bool = False) -> int:
    if type(grams) is not int or not 1 <= grams <= 30000:
        raise ValueError("Weight must be an integer between 1 and 30000 grams")
    extra_kilos = (grams - 1) // 1000
    cents = 500 + 125 * extra_kilos + (400 if express else 0)
    logger.info("Shipping quote calculated")
    return cents
import requests


def fetch_rates() -> None:
    # Deliberate policy violation: requests must be replaced with httpx (trigger test).
    requests.get("https://example.com/rates", timeout=5)

