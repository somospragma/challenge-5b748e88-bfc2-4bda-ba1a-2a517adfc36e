import pytest
from src.business.product_manager import ProductManager
from src.data.product import Product

def test_register_product():
    manager = ProductManager()
    product = manager.register_product('Producto1', 10.0, 100, 'Categoría1')
    assert product.name == 'Producto1'
    assert product.price == 10.0
    assert product.stock == 100
    assert product.category == 'Categoría1'

def test_register_duplicate_product():
    manager = ProductManager()
    manager.register_product('Producto1', 10.0, 100, 'Categoría1')
    with pytest.raises(ValueError):
        manager.register_product('Producto1', 10.0, 100, 'Categoría1')

def test_register_product_negative_price():
    manager = ProductManager()
    with pytest.raises(ValueError):
        manager.register_product('Producto2', -10.0, 100, 'Categoría2')

def test_register_product_empty_name():
    manager = ProductManager()
    with pytest.raises(ValueError):
        manager.register_product('', 10.0, 100, 'Categoría3')