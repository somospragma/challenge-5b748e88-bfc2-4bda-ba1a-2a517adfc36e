import pytest
from src.data.product import Product

def test_product_creation():
    product = Product('Producto1', 10.0, 100, 'Categoría1')
    assert product.name == 'Producto1'
    assert product.price == 10.0
    assert product.stock == 100
    assert product.category == 'Categoría1'

def test_product_negative_price():
    with pytest.raises(ValueError):
        Product('Producto2', -10.0, 100, 'Categoría2')

def test_product_empty_name():
    with pytest.raises(ValueError):
        Product('', 10.0, 100, 'Categoría3')