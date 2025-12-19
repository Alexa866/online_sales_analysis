from product import Product


class Cart:
    def __init__(self):
        self.cart_items = []

    def add_product(self, product: Product, quantity: int = 1):
        quantity = int(quantity)
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0.")

        self.cart_items.append((product, quantity))

    def total_value(self) -> float:
        total = 0
        for product, quantity in self.cart_items:
            total += product.price * quantity
        return total

    def display_cart(self):
        print("Conținut coș:")
        for product, quantity in self.cart_items:
            print(f"- {product.name} x{quantity} = {product.price * quantity:.2f}")
