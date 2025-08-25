from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# Setup Chrome options
options = Options()
options.add_argument("--start-maximized")

# Initialize WebDriver with WebDriverManager
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

# Wait setup
wait = WebDriverWait(driver, 20)

try:
    # Step 1: Open the FYC platform
    driver.get("https://indeedemo-fyc.watch.indee.tv/")
    print("✅ Opened FYC platform")

    # Step 2: Enter the PIN and click continue
    pin_input = wait.until(EC.presence_of_element_located((By.ID, "pin")))
    pin_input.send_keys("WVMVHWBS")
    print("✅ PIN entered")

    # Try clicking Continue or Submit button (to ensure compatibility)
    try:
        continue_or_submit = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Continue') or contains(text(), 'Submit')]")))
        continue_or_submit.click()
        print("✅ Clicked Continue or Submit button")
    except:
        print("⚠ Continue/Submit button not found")

    # Step 3: Wait for and click on the "Test Automation Project" poster
    poster = wait.until(EC.element_to_be_clickable((By.XPATH, "//p[contains(text(),'Test Automation Project')]/ancestor::a")))
    poster.click()
    print("✅ Opened Test Automation Project")

    # Step 4: Wait for and click Play button
    play_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "vjs-big-play-button")))
    play_button.click()
    print("▶ Video started")

    time.sleep(5)  # Let video play for 5 seconds

    # Step 5: Pause the video
    video_player = driver.find_element(By.CLASS_NAME, "video-js")
    webdriver.ActionChains(driver).move_to_element(video_player).click().perform()
    print("⏸ Video paused")

    time.sleep(2)

    # Step 6: Click Continue Watching if appears
    try:
        continue_watching = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Continue Watching')]")))
        continue_watching.click()
        print("✅ Clicked Continue Watching")
    except:
        print("ℹ Continue Watching button not found, skipping...")

    # Step 7: Click back button to return to homepage
    driver.back()
    print("↩ Returned to homepage")

    # Step 8: Log out by clicking the profile icon and selecting logout
    profile_icon = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@aria-label, 'User menu')]")))
    profile_icon.click()

    logout_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//li[contains(., 'Logout')]")))
    logout_button.click()
    print("👋 Logged out")

except Exception as e:
    print(f"❌ Error: {e}")

finally:
    driver.quit()
    print("✅ Script finished and browser closed")
