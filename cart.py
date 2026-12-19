"""Shopping cart helpers."""

def clear_cart(cart):
    cart.clear()
    return cart

def is_empty(cart):
    return len(cart) == 0

def add_item(cart, name, qty=1):
    cart[name] = cart.get(name, 0) + qty
    return cart


def total_price(cart, prices):
    total = 0
    for name, qty in cart.items():
        total += prices[name] * qty
    return round(total, 2)


def item_count(cart):
    return sum(cart.values())


def cheapest_price(prices):
    return min(prices.values())

def format_receipt(cart):
    if not cart:
        return "سبد خرید خالی است"

    receipt = "Receipt:\n"
    total = 0

    for item in cart:
        receipt += f"{item['name']} - {item['price']}\n"
        total += item['price']

    receipt += f"Total: {total}"
    return receipt

def apply_coupon_code(total, code):
    rates = {"OFF10": 0.10, "OFF20": 0.20}
    return round(total * (1 - rates.get(code, 0)), 2)
def most_expensive_item(cart, prices):
    if not cart:
        return None
    return max(cart, key=lambda name: prices[name])


def price_with_vat(total, rate=0.2):
    return round(total * (1 + rate), 2)
def is_empty(cart):
    return len(cart) == 0

def shipping_cost(total):
    if total < 50:
        return 4.99
    return 0
def remove_item(cart, name):
    cart.pop(name, None)
    return cart
