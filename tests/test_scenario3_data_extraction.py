import json
import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

from selenium.webdriver.common.by import By

@pytest.mark.extract
def test_extract_inventory_and_logout(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)

    login.login("standard_user", "secret_sauce")

    data = inventory.extract_inventory()

    with open("data/inventory_data.json", "w") as f:
        json.dump(data, f, indent=4)

    inventory.logout()

    assert driver.find_element(By.ID, "login-button").is_displayed()
