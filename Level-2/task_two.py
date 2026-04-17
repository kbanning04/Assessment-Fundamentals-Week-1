"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
The only variable you are allowed to use in the global scope is the basket below.
"""

basket = []


def add_to_basket(item: dict) -> list:
    """
    A function that adds items to a basket.
    """
    basket.append(item)
    return basket


def generate_receipt(basket: list) -> str:
    """
    A function that prints a receipt and the total of the basket.
    """
    if basket == []:
        return "Basket is empty"
    receipt = ""
    total = 0
    basket = checking_counts(basket)
    for item in basket:
        item_name = item["name"]
        item_price = item["price"]
        if item_price == 0:
            item_price = "Free"
        else:
            total += item_price
            item_price = "£" + str(f"{item_price:.2f}")
        receipt += item_name + " - " + item_price + "\n"
    receipt += "Total: £" + str(f"{total:.2f}")
    return receipt


def checking_counts(basket: list) -> list:
    """
    Checks how many of each product there is in the basket.
    """
    new_basket = []
    while basket != []:
        item = basket.pop(0)
        count = 1
        for product in basket:
            if product == item:
                count += 1
                basket.remove(product)

        item["name"] += f" x {count}"
        item["price"] *= count
        new_basket.append(item)
    return new_basket


if __name__ == "__main__":
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Milk",
        "price": 0.80
    })
    add_to_basket({
        "name": "Butter",
        "price": 1.20
    })
    print(generate_receipt(basket))
