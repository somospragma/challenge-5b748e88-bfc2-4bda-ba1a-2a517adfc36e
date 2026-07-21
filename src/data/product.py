class Product:
    def __init__(self, name: str, price: float, stock: int, category: str):
        if price < 0:
            raise ValueError('El precio no puede ser negativo')
        if not name:
            raise ValueError('El nombre del producto no puede estar vacío')
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category