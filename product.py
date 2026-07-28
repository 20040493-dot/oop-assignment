class Product:
    _count = 0

    def __init__(self, name, sku, price, quantity):
        self.name = name
        self.sku = sku
        self.price =price
        self.quantity =quantity
        Product._count += 1

    @property
    def price(self):
        return self._price
    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value

    @property
    def quantity(self):
        return self._quantity
    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("Quantity cannot be negative")
        self._quantity = value
    @property
    def line_value(self):
        return self.price * self.quantity
    @property
    def is_low_stock(self):
        return self.quantity < 5

    @staticmethod
    def is_valid_sku(sku):
        return (
            isinstance(sku, str)
            and len(sku) == 6
            and sku[:3].isalpha()
            and sku[3:].isdigit()
        )
    @classmethod
    def from_csv_line(cls, line):
        name, sku, price, quantity = line.split(",")
        return cls(
            name,
            sku,
            float(price),
            int (quantity)
        )
    @classmethod
    def count(cls):
        return cls._count

    def __repr__(self):
        return f"Product('{self.name}',  '{self.sku}', {self.price}, {self.quantity})"




