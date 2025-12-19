from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()

    manager.add_product(Product("Laptop PRO", 3999, 3))
    manager.add_product(Product("Mouse Wireless", 120, 15))
    manager.add_product(Product("Keyboard RGB", 350, 8))
    manager.add_product(Product("Headphones PRO", 550, 5))
    manager.add_product(Product("Monitor 27inch", 1100, 2))


if __name__ == "__main__":
    main()
