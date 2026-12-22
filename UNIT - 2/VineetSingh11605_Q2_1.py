# Name: Vineet Singh | ERP ID: 11605 | Unit: 2 | Question: 2.1
# Modular Retail Inventory & Billing System
import math
import datetime
import billing_utils as bu

inventory = {
    "P101": {"name": "Notebook",   "price": 60.0,   "stock": 100, "category": "Stationery"},
    "P102": {"name": "Pen Pack",   "price": 120.0,  "stock": 50,  "category": "Stationery"},
    "P201": {"name": "Rice 5kg",   "price": 350.0,  "stock": 30,  "category": "Grocery"},
    "P202": {"name": "Olive Oil",  "price": 650.0,  "stock": 20,  "category": "Grocery"},
    "P301": {"name": "Headphones", "price": 1500.0, "stock": 10,  "category": "Electronics"},
    "P302": {"name": "Power Bank", "price": 1800.0, "stock": 8,   "category": "Electronics"},
}
promo_categories = {"Grocery", "Stationery"}
cart = []                 # list of (code, qty)
purchased_categories = set()

print("Store opened:", datetime.date.today(), "| Using math v-module:", math.__name__)
print("\nAvailable items")
print(f"{'Code':<7}{'Name':<14}{'Price':>9}{'Stock':>7}")
for code, it in inventory.items():
    print(f"{code:<7}{it['name']:<14}{it['price']:>9.2f}{it['stock']:>7}")

while True:
    code = input("\nEnter item code (or 'done'): ").strip().upper()
    if code == "DONE":
        break
    if code not in inventory:
        print("Unknown code.")
        continue
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("Quantity must be a number.")
        continue
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"Invalid quantity (stock available: {inventory[code]['stock']}).")
        continue
    inventory[code]["stock"] -= qty
    cart.append((code, qty))
    purchased_categories.add(inventory[code]["category"])
    print("Added to cart.")

if not cart:
    print("Cart is empty.")
else:
    subtotal = sum(inventory[c]["price"] * q for c, q in cart)
    rate, discount, gst, total = bu.calculate_bill(subtotal)
    bu.print_invoice(cart, inventory, rate, discount, gst, total)
    print("Categories purchased  :", sorted(purchased_categories))
    print("Promo categories hit  :", sorted(purchased_categories & promo_categories) or "None")
    print("Promo not yet bought  :", sorted(promo_categories - purchased_categories) or "None")
    print("Reward points earned  :", bu.reward_points(total))
