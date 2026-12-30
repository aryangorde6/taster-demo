import pytest

from cornershop import Cart, Item, render


def test_total_adds_quantities():
    assert Cart().add("tea", 1250, 2).add("milk", 3000).total() == 5500


def test_discount_rounds_in_the_shops_favour():
    assert Cart().add("tea", 999).total(percent_off=10) == 900


def test_empty_cart_is_free():
    assert Cart().total() == 0


@pytest.mark.parametrize("off", [-1, 101])
def test_silly_discounts_are_refused(off):
    with pytest.raises(ValueError):
        Cart().total(percent_off=off)


@pytest.mark.parametrize("paise, quantity", [(-1, 1), (100, 0)])
def test_silly_items_are_refused(paise, quantity):
    with pytest.raises(ValueError):
        Item("tea", paise, quantity)


def test_receipt():
    text = render(Cart().add("tea", 1250, 2).add("rice", 125000), "Corner Shop")
    assert text == "Corner Shop\n2 x tea  Rs 25.00\n1 x rice  Rs 1,250.00\nTotal  Rs 1,275.00"
