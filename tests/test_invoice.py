from app.invoice import (
    calculate_subtotal,
    calculate_tax,
    calculate_invoice_total
)

def test_calculate_subtotal_four_items():
    # Arrange
    unit_price = 25000.0
    quantity = 4
    expected_subtotal = 100000.0

    # Act
    actual_subtotal = calculate_subtotal(unit_price, quantity)

    # Assert
    assert actual_subtotal == expected_subtotal


def test_calculate_tax_nineteen_percent():
    # Arrange
    subtotal = 100000.0
    tax_percentage = 19.0
    expected_tax = 19000.0

    # Act
    actual_tax = calculate_tax(subtotal, tax_percentage)

    # Assert
    assert actual_tax == expected_tax


def test_calculate_invoice_total_with_tax():
    # Arrange
    unit_price = 50000.0
    quantity = 2
    tax_percentage = 19.0
    expected_total = 119000.0

    # Act
    actual_total = calculate_invoice_total(unit_price, quantity, tax_percentage)

    # Assert
    assert actual_total == expected_total
