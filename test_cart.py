from cart import *


def test_existing():
    assert add_item({}, "pen", 2) == {"pen": 2}
    assert total_price({"pen": 2}, {"pen": 1.5}) == 3.0
    assert item_count({"pen": 2, "book": 1}) == 3
    assert cheapest_price({"pen": 1.5, "book": 12.0}) == 1.5


# Add one test function per story below, for example:
def test_remove_item():
    assert remove_item({"pen": 2, "book": 1}, "pen") == {"book": 1}
    assert remove_item({"pen": 2}, "book") == {"pen": 2}
    assert remove_item({}, "pen") == {}


def test_clear_cart():
    c = clear_cart({"pen": 1})
    assert c == {} and is_empty(c)


def test_price_with_vat():
    assert price_with_vat(100) == 120.0
    assert price_with_vat(50, 0.1) == 55.0    
    
def test_is_empty():
    assert is_empty({}) is True
    assert is_empty({"pen": 1}) is False

if __name__ == "__main__":
    # every test_* function in this file runs here
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()

    test_price_with_vat()        
    print("OK")
    # test_is_empty()
    def test_format_receipt():
     cart = [
        {"name": "Book", "price": 100},
        {"name": "Pen", "price": 50}
    ]

     result = format_receipt(cart)

     assert "Book - 100" in result
     assert "Pen - 50" in result
     assert "Total: 150" in result

def test_apply_coupon_code():
    assert apply_coupon_code(200, "OFF10") == 180.0
    assert apply_coupon_code(200, "OFF20") == 160.0
    assert apply_coupon_code(200, "XYZ") == 200
def test_most_expensive_item():
    assert most_expensive_item({"pen": 2, "book": 1}, {"pen": 1.5, "book": 12.0}) == "book"
    assert most_expensive_item({}, {"pen": 1.5}) is None

def test_shipping_cost():
    assert shipping_cost(49.99) == 4.99
    assert shipping_cost(50) == 0
    assert shipping_cost(100) == 0
    assert shipping_cost(30) == 4.99