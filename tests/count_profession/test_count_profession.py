import time
import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


class TestCountProfession:
    @pytest.fixture
    def setup_count_profesion_test(self, selenium):
        with allure.step("Открываем страницу профессий SkillBox"):
            selenium.get("https://skillbox.ru/courses/")
            kolvo = WebDriverWait(selenium, 10).until(
            lambda driver: driver.find_element(By.XPATH,
                                               "//button[contains(@class,'programs-filter-desktop__tab')]//span[contains(text(), 'Профессия')]"))
        kolvo.click()
        with allure.step("Находим фильтр Програмирование"):
            esche = WebDriverWait(selenium, 10).until(
            lambda driver: driver.find_element(By.XPATH,
                                               "//button[contains(@class, 'ui-load-more') and contains(., 'Ещё')]"))
        return esche

    def test_count_profession(self, setup_count_profesion_test):
        '''Шаги:
-Перейти на сайт https://skillbox.ru/courses/
-Найти блочный элемент с информацией о профессиях.
-Запомнить количество отображаемых профессий — 175.
-Нажать на блок «Профессии».

Ожидаемые результаты:
-В кнопке после профессий отображается надпись
 «Ещё 10 профессий из 144».'''
        with allure.step("Сравниваем подпись на кнопки под курсами"):
            real_text = "Ещё 12 программ из 163"
            esche = setup_count_profesion_test
            assert real_text in esche.text

    def test_another_profession(self, setup_count_profesion_test, selenium):
        '''Тест-кейс №2

        Шаги:
        -Перейти на сайт https://skillbox.ru/
        -Найти блочный элемент с информацией о профессиях.
        -Запомнить количество отображаемых профессий — 175.
        -Нажать на блок «Профессии».
        -Нажать на кнопку «Ещё 12 программ из 163».

        Ожидаемые результаты:
        -Проверить, что добавились новые блоки.
        -Кнопка после профессий отображает текст «Ещё 12 программ из 151».'''
        esche = setup_count_profesion_test
        real_text = "Ещё 12 программ из "
        esche.click()
        time.sleep(1)
        with allure.step("Проверяем количество курсов на кнопке 'Еще 12 программ...'"):
            esche2 = WebDriverWait(selenium, 10).until(
            lambda driver: driver.find_element(By.XPATH,
                                               "//button[contains(@class, 'ui-load-more') and contains(., 'Ещё')]"))
        assert real_text in esche2.text
