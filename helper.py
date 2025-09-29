import schedule
import time
import requests
import io
from PIL import Image
import undetected_chromedriver as uc

# ==== CONFIG ====
BOT_TOKEN = "8015356551:AAFZL1Z65PUckFiv0avkoyzVpc7Zht4d6yc"
CHAT_ID = "1426658677"
URL = "https://www.nseindia.com/market-data/top-gainers-losers"

# ==== FUNCTION: Take Screenshot in Memory ====
def take_fullpage_screenshot_memory():
    options = uc.ChromeOptions()
    options.headless = True
    driver = uc.Chrome(options=options)
    driver.get(URL)
    
    # Full page size
    page_width = driver.execute_script("return document.body.scrollWidth")
    page_height = driver.execute_script("return document.body.scrollHeight")
    driver.set_window_size(page_width, page_height)
    
    # Take screenshot in memory
    screenshot_bytes = driver.get_screenshot_as_png()
    driver.quit()
    
    # Convert to PIL Image (optional, e.g., for resizing)
    image = Image.open(io.BytesIO(screenshot_bytes))
    return image

# ==== FUNCTION: Send Screenshot to Telegram ====
def send_telegram_image_memory(image):
    # Save to in-memory buffer
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"
    requests.post(url, data={"chat_id": CHAT_ID}, files={"photo": buffer})

# ==== JOB ====
def job():
    img = take_fullpage_screenshot_memory()
    send_telegram_image_memory(img)
    print("Screenshot sent to Telegram!")

# ==== SCHEDULE ====
schedule.every().day.at("09:25").do(job)

print("Bot is running... waiting for 9:25 AM daily.")

while True:
    schedule.run_pending()
    time.sleep(30)

