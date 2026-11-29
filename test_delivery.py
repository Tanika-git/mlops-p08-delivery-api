import pytest
from app import Order, predict
from pydantic import ValidationError

def test_schema():
    order = Order(
        distance_km=4.2,
        prep_time_min=15,
        traffic_level=2,
        rain=0
    )
    assert order.traffic_level in [1, 2, 3]

def test_invalid_order():
    with pytest.raises(ValidationError):
        Order(distance_km=4.2, prep_time_min=15,
              traffic_level=9, rain=0)

def test_prediction():
    order = Order(distance_km=4.2, prep_time_min=15,
                  traffic_level=2, rain=0)
    assert predict(order)["delivery_min"] > 0
