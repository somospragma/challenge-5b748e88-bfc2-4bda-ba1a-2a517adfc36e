from src.data.product import Product

class ProductManager:
    def __init__(self):
        self.products = {}

    def register_product(self, name: str, price: float, stock: int, category: str):
        if name in self.products:
            raise ValueError('El producto ya existe')
        product = Product(name, price, stock, category)
        self.products[name] = product
        return product