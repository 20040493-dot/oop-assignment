
from inventory import Inventory
from product import Product


SAMPLE = [
       "MILK,MLK001,1.25,12",
       "Bread,BRD002,0.90,3",
       "Eggs,EGG003,2.40,30",
       "Coffee,COF004,7.50,2",

]
def main():
       inventory = Inventory.from_lines(SAMPLE)

       print("inventory Report")
       print("________________")

       for product in inventory.products.values():
           print(
               f"{product.name}: "
               f"{product.quantity} iteams,"
               f"line value= {product.line_value:.2f}"
           )



       print(f"\nTotal inventory value  : {inventory.total_value():.2f}")
       print(f"\nLow-stock products:")
       for product in inventory.products.values():
           if product.is_low_stock:
               print(f"-{product.name}")
       print(f"\nProducts created:{Product.count()}")
if __name__ == "__main__":
        main()



