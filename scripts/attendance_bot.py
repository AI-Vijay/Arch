from datetime import datetime, time
from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# ----------------- CONFIG -----------------
ATTENDANCE_URL = "https://javabykiran.com/jbkcrm/studentattendance/MTAwODMxNTM2MDAwMA=="
# "https://javabykiran.com/jbkcrm/studentattendance/MTAwODMxNTM2MDAwMA=="

# List of phone numbers to process
PHONE_NUMBERS = [
    "8767431818",
    "9422235035",
    "7972008575",
    "7218753440",
    "8806746496",
    "9699710518"
]

START_TIME = time(9, 30)           # 9:30 AM
END_TIME = time(11, 30)            # 11:30 AM
# ------------------------------------------

def is_within_time_window():
    now = datetime.now().time()
    # Note: If testing outside these hours, temporarily return True
    return START_TIME <= now <= END_TIME

def select_online_mode(driver):
    """
    Tries to select the 'Online' radio button using multiple strategies.
    """
    # 1) Try input with value='Online'
    radios = driver.find_elements(By.NAME, "mode")
    for r in radios:
        value = (r.get_attribute("value") or "").lower()
        if "online" in value:
            r.click()
            return True

    # 2) Try to find label containing 'Online'
    labels = driver.find_elements(By.TAG_NAME, "label")
    for label in labels:
        if "online" in label.text.lower():
            label.click()
            return True

    # 3) Fallback: just click the first radio
    if radios:
        radios[0].click()
        return True

    return False

def main():
    print(f"Checking time window... Current time: {datetime.now().time()}")
    
    if not is_within_time_window():
        print(f"Current time is outside {START_TIME} - {END_TIME}. Exiting.")
        return

    options = webdriver.ChromeOptions()
    # options.add_argument("--headless")  # Uncomment to run in background
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    try:
        # Loop through each phone number in the list
        for phone in PHONE_NUMBERS:
            try:
                print(f"\n--------------------------------")
                print(f"Processing number: {phone}")
                
                # Reloading the URL acts as the 'Refresh' to reset the form
                driver.get(ATTENDANCE_URL)
                wait = WebDriverWait(driver, 20)

                # Phone number field
                contact_input = wait.until(
                    EC.presence_of_element_located((By.ID, "contactNumber"))
                )
                contact_input.clear()
                contact_input.send_keys(phone)
                
                # Check for Submit Button availability
                # If the number is invalid or already submitted, this might fail or not appear
                try:
                    wait.until(EC.visibility_of_element_located((By.ID, "submitbutton")))
                except Exception:
                    print(f"Skipping {phone}: Submit section did not appear (Invalid or Already Submitted).")
                    continue # Skip to the next number in the list

                # Select "Online"
                if not select_online_mode(driver):
                    print(f"Could not find 'Online' mode for {phone}.")
                    continue

                # Click Submit
                form_btn = wait.until(
                    EC.element_to_be_clickable((By.ID, "form-btn"))
                )
                form_btn.click()
                print(f"Clicked Submit for {phone}.")

                # Wait and read message
                sleep(2)
                try:
                    msg_elem = driver.find_element(By.ID, "message")
                    print(f"Server message for {phone}: {msg_elem.text}")
                except Exception:
                    print("Attendance submitted (No explicit success message found).")

                # Small pause before refreshing for the next number
                sleep(1)

            except Exception as e:
                print(f"An error occurred while processing {phone}: {e}")
                # We catch the exception here so the loop continues to the next number
                continue

    except Exception as global_e:
        print(f"A critical driver error occurred: {global_e}")

    finally:
        driver.quit()
        print("\nAll numbers processed. Browser closed.")

if __name__ == "__main__":
    main()