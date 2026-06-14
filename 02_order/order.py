class OrderProcessor:

    TAX_RATE = 0.18
    DISCOUNT_THRESHOLD = 1000
    DISCOUNT_PERCENTAGE = 0.10

    def calculate_total(self, amount):
        if amount < 0:
            raise ValueError("Amount cannot be negative")

        tax = amount * self.TAX_RATE

        if amount >= self.DISCOUNT_THRESHOLD:
            discount = amount * self.DISCOUNT_PERCENTAGE
        else:
            discount = 0

        return amount + tax - discount

    def is_free_shipping(self, amount):
        return amount >= 500

    def get_order_status(self, paid):
        return "Confirmed" if paid else "Pending"