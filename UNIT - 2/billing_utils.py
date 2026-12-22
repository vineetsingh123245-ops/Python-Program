# Name: Vineet Singh | Roll No: 11605 | Unit: 2 | Question: 2.1 (helper module)
import math
from datetime import datetime

GST_RATE = 0.18


def discount_rate(subtotal):
    """Tiered discount."""
    if subtotal >= 5000:
        return 0.10
    if subtotal >= 2000:
        return 0.05
    return 0.0


def calculate_bill(subtotal):
    rate = discount_rate(subtotal)
    discount = round(subtotal * rate, 2)
    taxable = subtotal - discount
    gst = round(taxable * GST_RATE, 2)
    total = round(taxable + gst, 2)
    return rate, discount, gst, total


def reward_points(total):
    return math.floor(total / 100)


def print_invoice(cart, inventory, rate, discount, gst, total):
    print("\n" + "=" * 52)
    print(f"{'INVOICE':^52}")
    print(f"{'Date: ' + datetime.now().strftime('%d-%m-%Y %H:%M:%S'):^52}")
    print("=" * 52)
    print(f"{'Item':<20}{'Qty':>5}{'Price':>11}{'Amount':>12}")
    print("-" * 52)
    subtotal = 0
    for code, qty in cart:
        item = inventory[code]
        amount = item["price"] * qty
        subtotal += amount
        print(f"{item['name']:<20}{qty:>5}{item['price']:>11.2f}{amount:>12.2f}")
    print("-" * 52)
    print(f"{'Subtotal':<36}{subtotal:>16.2f}")
    print(f"{f'Discount ({int(rate * 100)}%)':<36}{-discount:>16.2f}")
    print(f"{'GST (18%)':<36}{gst:>16.2f}")
    print(f"{'GRAND TOTAL':<36}{total:>16.2f}")
    print("=" * 52)
