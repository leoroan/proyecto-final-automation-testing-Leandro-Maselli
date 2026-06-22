from selenium import webdriver
from selenium.webdriver.chrome.options import Options 
from selenium.common.exceptions import WebDriverException
from pathlib import Path

screens_dir = Path("reports/screens")
screens_dir.mkdir(parents=True, exist_ok=True)

def before_scenario(context, scenario):
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--window-size=1920,1080") 
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    context.driver = webdriver.Chrome(options=chrome_options)
    context.driver.maximize_window()

def after_scenario(context, scenario):
    context.driver.quit()

def after_step(context, step):
    if step.status == "failed":
        try:
            nombre = step.name.replace(" ", "_") + ".png"
            context.driver.save_screenshot(str(screens_dir / nombre))
        except WebDriverException:
            pass