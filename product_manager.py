from product import Product


class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, product: Product):
        self.products.append(product)

    def display_all_products(self):
        for product in self.products:
            print(product.display_info())

    def total_inventory_value(self) -> float:
        total = 0
        for product in self.products:
            total += product.price * product.quantity
        return total
    def remove_product_by_name(self, name: str) -> bool:
        for i, product in enumerate(self.products):
            if product.name.lower() == name.lower():
                del self.products[i]
                return True
        return False
