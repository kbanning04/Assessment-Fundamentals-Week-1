"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
The only variable you are allowed to use in the global scope is the basket below.
"""

basket = []


def add_to_basket(item: dict) -> list:
    """
    A function that adds items to a basket.
    """
    print(item)
    basket.append(item)
    print(basket)


def generate_receipt(basket: list) -> str:
    """
    A function that prints a receipt and the total of the basket.
    """
    if basket == []:
        return "Basket is empty"
    receipt = ""
    total = 0
    lines_of_receipt = []
    for item in basket:
        item_name = item["name"]
        item_price = item["price"]
        if item_price == 0:
            item_price = "Free"
        else:
            total += item_price
            item_price = f"{item_price:.2f}"
            item_price = "£" + str(item_price)
        lines_of_receipt.append(" - ".join([item_name, item_price]))
    for line in lines_of_receipt:
        receipt += line + "\n"
    receipt += "Total: £" + str(f"{total:.2f}")
    return receipt  # return the receipt string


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
