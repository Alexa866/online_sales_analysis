import random
from product import Product
from product_manager import ProductManager
from cart import Cart


def main():
    manager = ProductManager()


    manager.add_product(Product("Laptop PRO", 3999, 3))
    manager.add_product(Product("Mouse Wireless", 120, 15))
    manager.add_product(Product("Keyboard RGB", 350, 8))
    manager.add_product(Product("Headphones PRO", 550, 5))
    manager.add_product(Product("Monitor 27inch", 1100, 2))

    manager.add_product(Product("Laptop", 3500, 5))
    manager.add_product(Product("Mouse", 80, 20))
    manager.add_product(Product("Keyboard", 250, 10))
    manager.add_product(Product("Headphones", 300, 7))
    manager.add_product(Product("Monitor", 900, 4))

    cart = Cart()

    selected_products = random.sample(manager.products, 3)
    for p in selected_products:
        cart.add_product(p, quantity=1)

    cart.display_cart()
    print(f"\nTotal de plată: {cart.total_value():.2f}")



if __name__ == "__main__":
    main()
