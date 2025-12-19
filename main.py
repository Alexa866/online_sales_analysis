from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()

    manager.add_product(Product("Laptop", 3500, 5))
    manager.add_product(Product("Mouse", 80, 20))
    manager.add_product(Product("Keyboard", 250, 10))

    print("Produse disponibile:")
    manager.display_all_products()

    print(f"\nValoarea totală a inventarului: {manager.total_inventory_value():.2f}")


if __name__ == "__main__":
    main()
