import pytest
from application.merge_phone_email import CustomerEmail, CustomerMerger, CustomerPhone, FullCustomer


@pytest.mark.parametrize(
    "feedA, feedB, expected",
    [
        (
            [
                CustomerEmail(customer_id=1, email="1@a.com"),
                CustomerEmail(customer_id=2, email="2@a.com"),
                CustomerEmail(customer_id=3, email="3@a.com"),
            ],
            [
                CustomerPhone(customer_id=1, phone="1"),
                CustomerPhone(customer_id=3, phone="2"),
                CustomerPhone(customer_id=4, phone="4"),
            ],
            [
                FullCustomer(customer_id=1, email="1@a.com", phone="1"),
                FullCustomer(customer_id=2, email="2@a.com"),
                FullCustomer(customer_id=3, email="3@a.com", phone="2"),
                FullCustomer(customer_id=4, phone="4"),
            ],
        ),
        (
            [CustomerEmail(customer_id=1, email="1@a.com"), CustomerEmail(customer_id=3, email="3@a.com")],
            [CustomerPhone(customer_id=1, phone="1"), CustomerPhone(customer_id=3, phone="2")],
            [
                FullCustomer(customer_id=1, email="1@a.com", phone="1"),
                FullCustomer(customer_id=3, email="3@a.com", phone="2"),
            ],
        ),
        (
            [CustomerEmail(customer_id=1, email="1@a.com"), CustomerEmail(customer_id=3, email="3@a.com")],
            [CustomerPhone(customer_id=2, phone="2"), CustomerPhone(customer_id=4, phone="4")],
            [
                FullCustomer(customer_id=1, email="1@a.com"),
                FullCustomer(customer_id=2, phone="2"),
                FullCustomer(customer_id=3, email="3@a.com"),
                FullCustomer(customer_id=4, phone="4"),
            ],
        ),
    ],
)
def test_merge(feedA, feedB, expected):
    test = CustomerMerger()
    result = test.merge_feeds(feedA=feedA, feedB=feedB)

    for full_customer in expected:
        assert full_customer in result
