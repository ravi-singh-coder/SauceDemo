from selenium.webdriver.common.by import By

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver

    logo = (By.CLASS_NAME, "app_logo")
    items = (By.CLASS_NAME, "inventory_item")
    menu_btn = (By.ID, "react-burger-menu-btn")
    logout_btn = (By.ID, "logout_sidebar_link")

    def is_logo_visible(self):
        return self.driver.find_element(*self.logo).is_displayed()

    def extract_inventory(self):
        data = []
        products = self.driver.find_elements(*self.items)

        for product in products:
            data.append({
                "name": product.find_element(By.CLASS_NAME, "inventory_item_name").text,
                "price": product.find_element(By.CLASS_NAME, "inventory_item_price").text
            })
        return data

    def logout(self):
        self.driver.find_element(*self.menu_btn).click()
        self.driver.find_element(*self.logout_btn).click()
