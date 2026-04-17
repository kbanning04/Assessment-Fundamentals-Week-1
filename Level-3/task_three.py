"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
"""


def generate_invoice(receipt_string: str) -> str:
    """
    Generates a VAT invoice from a receipt.
    """
    if receipt_string == "Total: £0.00":
        zero_receipt = empty_receipt()
        return zero_receipt
    receipt_lines = receipt_string.split("\n")
    invoice = 'VAT RECEIPT\n'
    invoice += "\n"
    vat_free_total = 0
    for line in receipt_lines[:-1]:
        name_vs_price = line.split("£")
        invoice += name_vs_price[0] + "£"
        cost = name_vs_price[1]
        cost = float(cost)
        vat_free = cost * (0.8)
        invoice += str(f"{vat_free:.2f}") + "\n"
        vat_free_total += vat_free
    invoice += "\n"
    total = receipt_lines[-1]
    total_split_up = total.split("£")
    vat_included_price = float(total_split_up[1])
    vat_paid = vat_included_price - vat_free_total
    vat_included_price = str(f"{vat_included_price:.2f}")
    vat_paid = str(f"{vat_paid:.2f}")
    vat_free_total = str(f"{vat_free_total:.2f}")

    invoice += "Total: £" + vat_free_total + "\n"
    invoice += "VAT: £" + (vat_paid) + "\n"
    invoice += "Total inc VAT: £" + vat_included_price
    return invoice


def empty_receipt() -> str:
    """
    Generates an invoice for a receipt where nothing was bought.
    """
    invoice = "VAT RECEIPT\n\n"
    invoice += "Total: £0.00\n"
    invoice += "VAT: £0.00\n"
    invoice += "Total inc VAT: £0.00"
    return invoice


if __name__ == "__main__":
    receipt_string = """Bread x 2 - £3.60
Milk x 1 - £0.80
Butter x 1 - £1.20
Total: £5.60"""
    print(generate_invoice(receipt_string))
