"""
🧮 2. Merge partial data feeds

You receive two separate daily data feeds:

Feed A: contains customer_id, email

Feed B: contains customer_id, phone

The feeds may arrive in different orders, and not all customers appear in both.

Objective

Design a function that merges both feeds into a complete dataset with available info.

Pseudocode

record CustomerEmail:
    customer_id: String
    email: String

record CustomerPhone:
    customer_id: String
    phone: String

record FullCustomer:
    customer_id: String
    email: String?
    phone: String?

function merge_feeds(feedA: List<CustomerEmail>, feedB: List<CustomerPhone>): List<FullCustomer>
    # Implement efficient merging logic.

"""

from dataclasses import dataclass


@dataclass
class CustomerEmail:
    customer_id: str
    email: str


@dataclass
class CustomerPhone:
    customer_id: str
    phone: str


@dataclass
class FullCustomer:
    customer_id: str
    email: str | None = None
    phone: str | None = None


class CustomerMerger:
    def merge_feeds(self, feedA: list[CustomerEmail], feedB: list[CustomerPhone]) -> list["FullCustomer"]:
        id_to_email_map = {}
        for customer in feedA:
            id_to_email_map[customer.customer_id] = customer.email

        full_customers = []
        for customer in feedB:
            if email := id_to_email_map.get(customer.customer_id, None):
                full_customer = FullCustomer(customer_id=customer.customer_id, email=email, phone=customer.phone)
                full_customers.append(full_customer)
                del id_to_email_map[customer.customer_id]
            else:
                full_customer = FullCustomer(customer_id=customer.customer_id, phone=customer.phone)
                full_customers.append(full_customer)

        # left over ids must be feedA

        for customer_id, email in id_to_email_map.items():
            full_customers.append(FullCustomer(customer_id=customer_id, email=email))

        return full_customers
