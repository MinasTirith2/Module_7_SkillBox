import pytest
from allure_commons._allure import step
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


class TestFiletrMenu:
    @pytest.mark.parametrize('profession_name, filter_names', [
    ("Программирование", ["Бэкенд-разработка", "Веб-разработка", "Анализ данных", "IT-инфраструктура", "Остальное"]),
    ("Дизайн", ["Цифровой дизайн", "Дизайн Среды", "Мода и Фотография", "Остальное"]),
     ("Маркетинг", ["Бренд-маркетинг", "Электронная коммерция", "Остальное"])
    ])

    def test_filter_menu(self, profession_name, filter_names, selenium):
        '''Тест-кейс №3
Входные данные (массив):
Python
[
    ["Программирование", ["Бэкенд-разработка", "Веб-разработка", "Анализ данных", "IT-инфраструктура", "Остальное"]],
    ["Дизайн", ["Цифровой дизайн", "Дизайн Среды", "Мода и Фотография", "Остальное"]],
    ["Маркетинг", ["Бренд-маркетинг", "Электронная коммерция", "Остальное"]]
]
Шаги:
-Перейти на сайт https://skillbox.ru/courses/?type=profession
-Нажать на кнопку (название категории) из массива данных.

Ожидаемые результаты:
-Проверить, что в левой части фильтра находятся
 кнопки-фильтры конкретной подпрофессии из списка.'''
        with step('Открытие страницы https://skillbox.ru/code/?type=profession'):
            selenium.get("https://skillbox.ru/code/?type=profession")
        with step('Выбор фильтра курсов'):
            selenium.find_element(By.LINK_TEXT, profession_name)
        with step("Ожидание появления программ"):
            filter_blocks = WebDriverWait(selenium, 10).until(
                lambda driver: driver.find_element(By.CSS_SELECTOR, '.programs-filter-directions__subitem a')
                ).find_elements(By.CSS_SELECTOR, 'a')
        with step('Провверка кнопок фильтрации'):
            for actual_filter, expected_filter in zip(filter_blocks, filter_names):
                assert actual_filter.text == expected_filter
        assert True