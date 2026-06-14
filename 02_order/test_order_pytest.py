import pytest
from order import OrderProcessor


@pytest.fixture
def processor():
    return OrderProcessor()


def test_total_without_discount(processor):
    assert processor.calculate_total(500) == 590


def test_total_with_discount(processor):
    assert processor.calculate_total(1200) == 1296


def test_free_shipping_true(processor):
    assert processor.is_free_shipping(600) is True


def test_free_shipping_false(processor):
    assert processor.is_free_shipping(300) is False


def test_order_confirmed(processor):
    assert processor.get_order_status(True) == "Confirmed"


def test_order_pending(processor):
    assert processor.get_order_status(False) == "Pending"


def test_negative_amount(processor):
    with pytest.raises(ValueError):
        processor.calculate_total(-100)