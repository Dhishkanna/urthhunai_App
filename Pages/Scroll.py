from appium.webdriver.common.touch_action import TouchAction
from selenium.webdriver.common.by import By

def scroll_until_element_found(self,scroll_direction, element_value, max_attempts=5):
    def is_element_present(value):
        try:
            self.driver.find_element(By.XPATH, value)
            return True
        except:
            return False
    attempts = 0
    while attempts < max_attempts:
        # Check if the element is present
        if is_element_present(element_value):
            print("Element found!")
            break
        # Scroll
        action = TouchAction(self.driver)
        height = self.driver.get_window_rect()['height']
        print(height)
        width = self.driver.get_window_rect()['width']
        if scroll_direction == 'up':
            self.driver.swipe(150, height*0.1, 150, height*0.8, 1000)
        elif scroll_direction == 'down':
            self.driver.swipe(150, height*0.8, 150, height*0.1, 1000)
        attempts += 1
    if attempts == max_attempts:
        print("Element not found after scrolling.")
