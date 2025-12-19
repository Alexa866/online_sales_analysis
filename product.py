class Product:
    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)

    def display_info(self) -> str:
        return f"Product(name='{self.name}', price={self.price:.2f}, quantity={self.quantity})"

    def update_quantity(self, new_quantity: int) -> None:
        new_quantity = int(new_quantity)
        if new_quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.quantity = new_quantity
