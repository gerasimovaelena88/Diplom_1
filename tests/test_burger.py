import pytest
from unittest.mock import Mock, patch
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
class TestBurger:
    
    # Тесты для __init__
    def test_burger_init(self):
        """Тест инициализации бургера"""
        burger = Burger()
        assert burger.bun is None
        assert burger.ingredients == []

    # Тесты для set_buns
    def test_set_buns(self):
        """Тест установки булочки"""
        burger = Burger()
        mock_bun = Mock(spec=Bun)
        
        burger.set_buns(mock_bun)
        
        assert burger.bun == mock_bun

    # Тесты для add_ingredient
    def test_add_ingredient(self):
        """Тест добавления одного ингредиента"""
        burger = Burger()
        mock_ingredient = Mock(spec=Ingredient)
        
        burger.add_ingredient(mock_ingredient)
        
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient

    @pytest.mark.parametrize('num_ingredients', [2, 5, 10])
    def test_add_multiple_ingredients(self, num_ingredients):
        """Тест добавления нескольких ингредиентов"""
        burger = Burger()
        mock_ingredients = [Mock(spec=Ingredient) for _ in range(num_ingredients)]
        
        for ingredient in mock_ingredients:
            burger.add_ingredient(ingredient)
        
        assert len(burger.ingredients) == num_ingredients
        assert burger.ingredients == mock_ingredients

    # Тесты для remove_ingredient
    def test_remove_ingredient(self):
        """Тест удаления ингредиента"""
        burger = Burger()
        mock_ingredients = [Mock(spec=Ingredient) for _ in range(3)]
        
        for ingredient in mock_ingredients:
            burger.add_ingredient(ingredient)
        
        burger.remove_ingredient(1)
        
        assert len(burger.ingredients) == 2
        assert burger.ingredients[0] == mock_ingredients[0]
        assert burger.ingredients[1] == mock_ingredients[2]

    @pytest.mark.parametrize('index_to_remove', [0, 1, 2])
    def test_remove_ingredient_different_positions(self, index_to_remove):
        """Тест удаления ингредиента из разных позиций"""
        burger = Burger()
        mock_ingredients = [Mock(spec=Ingredient) for _ in range(3)]
        
        for ingredient in mock_ingredients:
            burger.add_ingredient(ingredient)
        
        burger.remove_ingredient(index_to_remove)
        
        expected_ingredients = [mock_ingredients[i] for i in range(3) if i != index_to_remove]
        assert burger.ingredients == expected_ingredients

    def test_remove_ingredient_empty_burger(self):
        """Тест удаления ингредиента из пустого бургера"""
        burger = Burger()
        
        with pytest.raises(IndexError):
            burger.remove_ingredient(0)

    def test_remove_ingredient_invalid_index(self):
        """Тест удаления ингредиента с неверным индексом"""
        burger = Burger()
        burger.add_ingredient(Mock(spec=Ingredient))
        
        with pytest.raises(IndexError):
            burger.remove_ingredient(5)

    # Тесты для move_ingredient
    @pytest.mark.parametrize('initial_index,new_index', [
        (0, 1),  # Первый на второе место
        (1, 0),  # Второй на первое место
        (0, 2),  # Первый на последнее место
        (2, 0),  # Последний на первое место
    ])
    def test_move_ingredient(self, initial_index, new_index):
        """Тест перемещения ингредиента"""
        burger = Burger()
        mock_ingredients = [Mock(spec=Ingredient) for _ in range(3)]
        
        for ingredient in mock_ingredients:
            burger.add_ingredient(ingredient)
        
        ingredient_to_move = mock_ingredients[initial_index]
        burger.move_ingredient(initial_index, new_index)
        
        # Проверяем, что ингредиент переместился
        assert burger.ingredients[new_index] == ingredient_to_move
        # Проверяем общее количество
        assert len(burger.ingredients) == 3

    def test_move_ingredient_same_position(self):
        """Тест перемещения ингредиента на ту же позицию"""
        burger = Burger()
        mock_ingredients = [Mock(spec=Ingredient) for _ in range(3)]
        
        for ingredient in mock_ingredients:
            burger.add_ingredient(ingredient)
        
        original_order = burger.ingredients.copy()
        burger.move_ingredient(1, 1)
        
        assert burger.ingredients == original_order

    def test_move_ingredient_out_of_bounds(self):
        """Тест перемещения с неверными индексами"""
        burger = Burger()
        mock_ingredients = [Mock(spec=Ingredient) for _ in range(2)]
        
        for ingredient in mock_ingredients:
            burger.add_ingredient(ingredient)
        
        with pytest.raises(IndexError):
            burger.move_ingredient(5, 0)
        
        burger.move_ingredient(0, 5)
        assert len(burger.ingredients) == 2

    # Тесты для get_price
    def test_get_price_with_bun_only(self):
        """Тест расчета цены только с булочкой"""
        burger = Burger()
        mock_bun = Mock(spec=Bun)
        mock_bun.get_price.return_value = 100.0
        
        burger.set_buns(mock_bun)
        
        price = burger.get_price()
        
        # Булочка учитывается дважды (верхняя и нижняя)
        assert price == 200.0
        mock_bun.get_price.assert_called_once()

    def test_get_price_with_ingredients(self):
        """Тест расчета цены с булочкой и ингредиентами"""
        burger = Burger()
        
        # Мокаем булочку
        mock_bun = Mock(spec=Bun)
        mock_bun.get_price.return_value = 50.0
        
        # Мокаем ингредиенты
        mock_ingredient1 = Mock(spec=Ingredient)
        mock_ingredient1.get_price.return_value = 30.0
        
        mock_ingredient2 = Mock(spec=Ingredient)
        mock_ingredient2.get_price.return_value = 20.0
        
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        
        price = burger.get_price()
        
        # Ожидаемая цена: 50*2 + 30 + 20 = 150
        assert price == 150.0
        mock_bun.get_price.assert_called_once()
        mock_ingredient1.get_price.assert_called_once()
        mock_ingredient2.get_price.assert_called_once()

    def test_get_price_without_bun(self):
        """Тест что get_price выбрасывает AttributeError без булочки"""
        burger = Burger()
        mock_ingredient = Mock(spec=Ingredient)
        mock_ingredient.get_price.return_value = 30.0
        
        burger.add_ingredient(mock_ingredient)
        
        # ДОЛЖЕН выбросить AttributeError при попытке вызвать None.get_price()
        with pytest.raises(AttributeError) as exc_info:
            burger.get_price()

        # Проверить сообщение ошибки
        assert "'NoneType' object has no attribute 'get_price'" in str(exc_info.value)

    @pytest.mark.parametrize('bun_price,ingredient_prices,expected', [
    (100, [50, 75], 325),      # 100*2 + 50 + 75 = 325
    (50, [30, 20, 10], 160),   # 50*2 + 30 + 20 + 10 = 160
    (200, [], 400),            # 200*2 + 0 = 400
    (75.5, [25.25, 15.75], 192.0),  # ИСПРАВЛЕНО: 75.5*2 + 25.25 + 15.75 = 192.0
    ])
    def test_get_price_parametrized(self, bun_price, ingredient_prices, expected):
        """Параметризованный тест расчета цены"""
        burger = Burger()
        
        # Мокаем булочку
        mock_bun = Mock(spec=Bun)
        mock_bun.get_price.return_value = bun_price
        
        # Мокаем ингредиенты
        mock_ingredients = []
        for price in ingredient_prices:
            mock_ing = Mock(spec=Ingredient)
            mock_ing.get_price.return_value = price
            mock_ingredients.append(mock_ing)
        
        burger.set_buns(mock_bun)
        for ingredient in mock_ingredients:
            burger.add_ingredient(ingredient)
        
        actual_price = burger.get_price()
        
        # Используем approx для сравнения дробных чисел
        assert actual_price == pytest.approx(expected, rel=1e-9)

    # Тесты для get_receipt
    def test_get_receipt_with_bun_only(self):
        """Тест получения чека только с булочкой"""
        burger = Burger()
        mock_bun = Mock(spec=Bun)
        mock_bun.get_name.return_value = "Black Bun"
        mock_bun.get_price.return_value = 100.0
        
        burger.set_buns(mock_bun)
        
        receipt = burger.get_receipt()
        
        expected_receipt = (
            "(==== Black Bun ====)\n"
            "(==== Black Bun ====)\n\n"
            "Price: 200.0"
        )
        
        assert receipt == expected_receipt
        assert mock_bun.get_name.call_count == 2

    def test_get_receipt_with_ingredients(self):
        """Тест получения чека с ингредиентами"""
        burger = Burger()
        
        # Мокаем булочку
        mock_bun = Mock(spec=Bun)
        mock_bun.get_name.return_value = "White Bun"
        mock_bun.get_price.return_value = 50.0
        
        # Мокаем ингредиенты
        mock_ingredient1 = Mock(spec=Ingredient)
        mock_ingredient1.get_type.return_value = "SAUCE"
        mock_ingredient1.get_name.return_value = "Ketchup"
        mock_ingredient1.get_price.return_value = 30.0
        
        mock_ingredient2 = Mock(spec=Ingredient)
        mock_ingredient2.get_type.return_value = "FILLING"
        mock_ingredient2.get_name.return_value = "Cheese"
        mock_ingredient2.get_price.return_value = 40.0
        
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        
        receipt = burger.get_receipt()
        
        expected_receipt = (
            "(==== White Bun ====)\n"
            "= sauce Ketchup =\n"
            "= filling Cheese =\n"
            "(==== White Bun ====)\n\n"
            "Price: 170.0"
        )
        
        assert receipt == expected_receipt

    @pytest.mark.parametrize('bun_name,ingredient_data,expected_lines', [
        (
            "Sesame Bun",
            [("SAUCE", "Mayo"), ("FILLING", "Beef")],
            [
                "(==== Sesame Bun ====)",
                "= sauce Mayo =",
                "= filling Beef =",
                "(==== Sesame Bun ====)",
                "",
                "Price: "
            ]
        ),
        (
            "Whole Wheat",
            [("FILLING", "Chicken"), ("SAUCE", "BBQ"), ("FILLING", "Bacon")],
            [
                "(==== Whole Wheat ====)",
                "= filling Chicken =",
                "= sauce BBQ =",
                "= filling Bacon =",
                "(==== Whole Wheat ====)",
                "",
                "Price: "
            ]
        ),
    ])
    def test_get_receipt_parametrized(self, bun_name, ingredient_data, expected_lines):
        """Параметризованный тест получения чека"""
        burger = Burger()
        
        # Мокаем булочку
        mock_bun = Mock(spec=Bun)
        mock_bun.get_name.return_value = bun_name
        mock_bun.get_price.return_value = 100.0  # Любая цена для теста
        
        # Мокаем ингредиенты
        mock_ingredients = []
        total_price = 200.0  # Цена двух булочек
        
        for ingredient_type, ingredient_name in ingredient_data:
            mock_ing = Mock(spec=Ingredient)
            mock_ing.get_type.return_value = ingredient_type
            mock_ing.get_name.return_value = ingredient_name
            mock_ing.get_price.return_value = 50.0  # Любая цена для теста
            total_price += 50.0
            mock_ingredients.append(mock_ing)
        
        burger.set_buns(mock_bun)
        for ingredient in mock_ingredients:
            burger.add_ingredient(ingredient)
        
        receipt = burger.get_receipt()
        
        # Проверяем, что все ожидаемые строки присутствуют
        for line in expected_lines:
            assert line in receipt
        
        # Проверяем строку с ценой
        assert f"Price: {total_price}" in receipt

    def test_get_receipt_ingredient_type_lowercase(self):
        """Тест, что тип ингредиента приводится к нижнему регистру"""
        burger = Burger()
        
        mock_bun = Mock(spec=Bun)
        mock_bun.get_name.return_value = "Bun"
        mock_bun.get_price.return_value = 100.0
        
        mock_ingredient = Mock(spec=Ingredient)
        mock_ingredient.get_type.return_value = "SAUCE"  # Верхний регистр
        mock_ingredient.get_name.return_value = "Garlic"
        mock_ingredient.get_price.return_value = 50.0
        
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        
        receipt = burger.get_receipt()
        
        # Проверяем, что в чеке тип ингредиента в нижнем регистре
        assert "= sauce Garlic =" in receipt
        assert "= SAUCE Garlic =" not in receipt

    def test_get_receipt_without_bun(self):
        """Тест проверяет, что get_receipt выбрасывает AttributeError"""
        burger = Burger()
        
        # ДОЛЖЕН выбросить AttributeError
        with pytest.raises(AttributeError) as exc_info:
            burger.get_receipt()
        
        # Проверку сообщения об ошибке
        assert "'NoneType' object has no attribute 'get_name'" in str(exc_info.value)
