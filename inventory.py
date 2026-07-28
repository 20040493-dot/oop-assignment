from product import Product


class Inventory:
    def __init__(self):
        self.products= {}


    def add(self, product):
         self.products[product.sku] = product

    def find(self, sku):
        return self.products.get(sku)
    def remove(self, sku):
        if sku in self.products[sku]:
            del self.products[sku]

    def total_value(self):
        total = 0
        for product in self.products.values():
            total += product.price * product.quantity
        return total
    @classmethod
    def from_lines(cls, lines):
        inventory = cls()

        for line in lines:
            product = Product.from_csv_line(line)
            inventory.add(product)

        return inventory