

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

class CheckSpeed():
    def __init__(self):
        self.driver = webdriver.Chrome()
        self.up = 0
        self.dwn = 0

    def get_speed(self):
        self.driver.get("https://www.speedtest.net/")
        time.sleep(3)

        go_btn = self.driver.find_element(By.XPATH,value = '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[2]/a/span[4]')
        go_btn.click()

        time.sleep(38)
        self.up = self.driver.find_element(By.XPATH,value='//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[1]/div/div[2]/span').text
        self.dwn = self.driver.find_element(By.XPATH,value='//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[2]/div/div[2]/span').text
        print(f"Download Speed: {self.dwn}")
        print(f"Upload Speed: {self.up}")




bot = CheckSpeed()
bot.get_speed()