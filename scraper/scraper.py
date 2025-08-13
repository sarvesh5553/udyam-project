from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import json
import time

# Set up Chrome options
chrome_options = Options()
chrome_options.add_argument("--start-maximized")  # optional
chrome_options.add_argument("--disable-blink-features=AutomationControlled")  # optional

# Create Service object
service = Service(ChromeDriverManager().install())

# Launch Chrome
driver = webdriver.Chrome(service=service, options=chrome_options)

# Open Udyam Registration Page
driver.get("https://udyamregistration.gov.in/UdyamRegistration.aspx")
time.sleep(5)  # Wait for page load

# Parse HTML with BeautifulSoup
soup = BeautifulSoup(driver.page_source, "html.parser")

fields = []

# Find all input/select fields
for inp in soup.find_all(["input", "select"]):
    field_id = inp.get("id") or inp.get("name")
    if not field_id:
        continue
    label_tag = soup.find("label", {"for": field_id})
    label = label_tag.get_text(strip=True) if label_tag else field_id
    fields.append({
        "name": field_id,
        "label": label,
        "type": inp.get("type", "text"),
        "pattern": inp.get("pattern"),
        "required": bool(inp.get("required"))
    })

# Close browser
driver.quit()

# Save to JSON file
with open("fields.json", "w") as f:
    json.dump(fields, f, indent=2)

print("✅ Fields saved to fields.json")
