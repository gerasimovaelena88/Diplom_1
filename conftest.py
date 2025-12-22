import pytest
from unittest.mock import Mock
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


@pytest.fixture
def mock_bun():
    """Фикстура для создания мока булочки"""
    bun = Mock(spec=Bun)
    bun.get_name.return_value = "Test Bun"
    bun.get_price.return_value = 100.0
    return bun


@pytest.fixture
def mock_ingredient():
    """Фикстура для создания мока ингредиента"""
    ingredient = Mock(spec=Ingredient)
    ingredient.get_name.return_value = "Test Ingredient"
    ingredient.get_type.return_value = "SAUCE"
    ingredient.get_price.return_value = 50.0
    return ingredient


@pytest.fixture
def burger_with_items(mock_bun, mock_ingredient):
    """Фикстура для создания бургера с булочкой и ингредиентом"""
    from praktikum.burger import Burger
    burger = Burger()
    burger.set_buns(mock_bun)
    burger.add_ingredient(mock_ingredient)
    return burger
    