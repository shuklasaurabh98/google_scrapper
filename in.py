# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import Select
# import pandas as pd
# import time

# # Initialize the driver
# driver = webdriver.Chrome()  # Or specify path: webdriver.Chrome(executable_path='/path/to/chromedriver')
# wait = WebDriverWait(driver, 10)

# # Open the website
# driver.get("https://www.indiatvnews.com/india-pin-codes")
# time.sleep(3)  # Initial load delay (increased slightly)

# # List to hold all scraped data
# all_data = []

# # Find state dropdown
# try:
#     state_dropdown = Select(wait.until(EC.presence_of_element_located((By.ID, "stateselection"))))
#     states = state_dropdown.options[1:]  # Skip the first empty option
# except Exception as e:
#     print(f"Error finding state dropdown: {e}")
#     driver.quit()
#     exit()

# for state_option in states:
#     state_name = state_option.text.strip()
#     if not state_name:
#         continue
    
#     print(f"Processing state: {state_name}")
#     state_dropdown.select_by_visible_text(state_name)
#     time.sleep(3)  # Wait for districts to load (increased)
    
#     # Find district dropdown (re-find in case of dynamic changes)
#     try:
#         district_dropdown = Select(wait.until(EC.presence_of_element_located((By.ID, "selectiondistrict"))))
#         districts = district_dropdown.options[1:]  # Skip empty
#     except Exception as e:
#         print(f"Error finding district dropdown for {state_name}: {e}")
#         continue
    
#     for district_option in districts:
#         district_name = district_option.text.strip()
#         if not district_name:
#             continue
        
#         print(f"  Processing district: {district_name}")
#         district_dropdown.select_by_visible_text(district_name)
#         time.sleep(3)  # Wait for post offices to load
        
#         # Find post office dropdown (re-find)
#         try:
#             postoffice_dropdown = Select(wait.until(EC.presence_of_element_located((By.ID, "postoffice"))))
#             postoffices = postoffice_dropdown.options[1:]  # Skip empty
#         except Exception as e:
#             print(f"Error finding post office dropdown for {district_name}: {e}")
#             continue
        
#         # Loop over post offices directly (no indexing needed)
#         for po_option in postoffices:
#             po_name = po_option.text.strip()
#             if not po_name:
#                 continue
            
#             print(f"    Processing post office: {po_name}")
#             postoffice_dropdown.select_by_visible_text(po_name)
#             time.sleep(4)  # Wait for table to load (increased for safety)
            
#             # Scrape the table
#             try:
#                 table = wait.until(EC.presence_of_element_located((By.ID, "pincode-table")))  # Adjust if ID is wrong
#                 rows = table.find_elements(By.TAG_NAME, "tr")[1:]  # Skip header
                
#                 for row in rows:
#                     cols = row.find_elements(By.TAG_NAME, "td")
#                     if len(cols) >= 5:
#                         office = cols[0].text.strip()
#                         taluka = cols[1].text.strip()
#                         district = cols[2].text.strip()
#                         state = cols[3].text.strip()
#                         pincode = cols[4].text.strip()
                        
#                         all_data.append({
#                             'Office': office,
#                             'Taluka': taluka,
#                             'District': district,
#                             'State': state,
#                             'Pincode': pincode
#                         })
#                         print(f"      Scraped: {office} - {pincode}")
#                     else:
#                         print(f"      Skipping row with insufficient columns: {len(cols)}")
                        
#             except Exception as e:
#                 print(f"Error scraping table for {po_name}: {e}")
#                 # Optional: Refresh page if stale
#                 # driver.refresh()
#                 # time.sleep(2)
#                 continue

# # Close the driver
# driver.quit()

# # Save to CSV
# if all_data:
#     df = pd.DataFrame(all_data)
#     df.to_csv('india_pin_codes.csv', index=False, encoding='utf-8')
#     print(f"Scraping complete. Data saved to india_pin_codes.csv with {len(all_data)} records.")
# else:
#     print("No data scraped.")


# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait, Select
# from selenium.webdriver.support import expected_conditions as EC
# from bs4 import BeautifulSoup
# import pandas as pd
# import time
# import random  # For optional random delays

# # Data storage
# data_rows = []
# headers = ['state', 'district', 'post_office', 'office_name', 'taluka', 'pincode', 'city']

# # Initialize driver
# driver = webdriver.Chrome()
# wait = WebDriverWait(driver, 10)

# # Open website
# driver.get("https://www.indiatvnews.com/india-pin-codes")
# time.sleep(3)

# # Step 1: Select states
# state_dropdown_elem = wait.until(EC.presence_of_element_located((By.ID, "stateselection")))
# state_dropdown = Select(state_dropdown_elem)
# state_options = state_dropdown.options[1:]  # Skip empty

# for state_option in state_options:
#     state_name = state_option.text.strip()
#     if not state_name:
#         continue

#     print(f"Processing state: {state_name}")
#     state_dropdown.select_by_visible_text(state_name)
#     time.sleep(random.uniform(2, 4))  # Random delay for loading

#     # Step 2: Select districts (re-find after state selection)
#     try:
#         district_dropdown_elem = wait.until(EC.presence_of_element_located((By.ID, "selectiondistrict")))
#         district_dropdown = Select(district_dropdown_elem)
#         district_options = district_dropdown.options[1:]  # Skip empty
#     except Exception as e:
#         print(f"Error loading districts for {state_name}: {e}")
#         continue

#     for district_option in district_options:
#         district_name = district_option.text.strip()
#         if not district_name:
#             continue

#         print(f"  Processing district: {district_name}")
#         district_dropdown.select_by_visible_text(district_name)
#         time.sleep(random.uniform(2, 4))

#         # Step 3: Select post offices (re-find after district selection)
#         try:
#             postoffice_dropdown_elem = wait.until(EC.presence_of_element_located((By.ID, "postoffice")))
#             postoffice_dropdown = Select(postoffice_dropdown_elem)
#             postoffice_options = postoffice_dropdown.options[1:]  # Skip empty
#         except Exception as e:
#             print(f"Error loading post offices for {district_name}: {e}")
#             continue

#         for po_option in postoffice_options:
#             postoffice_name = po_option.text.strip()
#             if not postoffice_name:
#                 continue

#             print(f"    Processing post office: {postoffice_name}")
#             postoffice_dropdown.select_by_visible_text(postoffice_name)
#             time.sleep(random.uniform(3, 5))  # Longer wait for table

#             # Step 4: Parse table with BeautifulSoup
#             try:
#                 soup = BeautifulSoup(driver.page_source, 'html.parser')
#                 # Adjust selector: Inspect page for exact table ID/class, e.g., 'pincode-table' or 'table'
#                 table = soup.find('table', id='pincode-table') or soup.find('table', class_='table') or soup.find('table')
#                 if not table:
#                     print(f"      No table found for {postoffice_name}")
#                     continue

#                 rows = table.find_all('tr')[1:]  # Skip header
#                 for row in rows:
#                     cols = row.find_all('td')
#                     if len(cols) >= 5:  # Assuming 5+ columns
#                         office_name = cols[0].text.strip()  # Office/Branch
#                         taluka = cols[1].text.strip()
#                         district_from_row = cols[2].text.strip()  # Might match district_name
#                         # State not in row? Use from dropdown
#                         state_in_row = cols[3].text.strip() if len(cols) > 3 else state_name
#                         pincode = cols[4].text.strip()  # Adjust index if pincode is cols[3]
#                         city = cols[5].text.strip() if len(cols) > 5 else ''  # If extra column for city

#                         # Append with all 7 fields (use dropdown values where constant)
#                         data_rows.append([
#                             state_name,
#                             district_name,
#                             postoffice_name,
#                             office_name,
#                             taluka,
#                             pincode,
#                             city  # Or use district_from_row if city is not present
#                         ])
#                         print(f"      Added: {office_name} - {pincode} (Taluka: {taluka})")
#                     else:
#                         print(f"      Skipping invalid row for {postoffice_name}: {len(cols)} columns")
#             except Exception as e:
#                 print(f"Error parsing table for {postoffice_name}: {e}")
#                 continue

#         # Reset post office dropdown (select empty option)
#         postoffice_dropdown.select_by_index(0)
#         time.sleep(1)

#     # Reset district dropdown
#     district_dropdown.select_by_index(0)
#     time.sleep(1)

# # Reset state (optional, at end)
# state_dropdown.select_by_index(0)

# # Close driver
# driver.quit()

# # Save to CSV
# if data_rows:
#     df = pd.DataFrame(data_rows, columns=headers)
#     df.to_csv("location_detail.csv", index=False, encoding='utf-8')
#     print(f"All data saved to location_detail.csv with {len(data_rows)} records.")
# else:
#     print("No data scraped.")

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

# Initialize WebDriver
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.indiatvnews.com/india-pin-codes")

wait = WebDriverWait(driver, 15)
all_data = []

try:
    # Wait for state dropdown
    state_dropdown = wait.until(EC.presence_of_element_located((By.ID, "stateselection")))
    states = Select(state_dropdown)

    # Iterate through all states (skip default option)
    for s_index in range(1, len(states.options)):
        state_name = states.options[s_index].text.strip()
        print(f"🟢 Processing state: {state_name}")
        states.select_by_index(s_index)
        time.sleep(2)

        # Wait and get district dropdown
        district_dropdown = wait.until(EC.presence_of_element_located((By.ID, "selectiondistrict")))
        districts = Select(district_dropdown)

        for d_index in range(1, len(districts.options)):
            district_name = districts.options[d_index].text.strip()
            print(f"   🔹 District: {district_name}")
            districts.select_by_index(d_index)
            time.sleep(2)

            # Wait and get post office dropdown
            try:
                post_dropdown = wait.until(EC.presence_of_element_located((By.ID, "postoffice")))
                posts = Select(post_dropdown)
            except:
                print(f"⚠️ No post offices for district: {district_name}")
                continue

            for p_index in range(1, len(posts.options)):
                post_name = posts.options[p_index].text.strip()
                print(f"      🏤 Post Office: {post_name}")
                posts.select_by_index(p_index)
                time.sleep(2)

                # Click on submit button
                try:
                    submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@type='submit']")))
                    submit_btn.click()
                except:
                    print("⚠️ Submit button not clickable, skipping...")
                    continue

                # Wait for results table
                try:
                    table = wait.until(EC.presence_of_element_located((By.XPATH, "//table[@class='table table-striped']")))
                    rows = table.find_elements(By.XPATH, ".//tbody/tr")
                    for row in rows:
                        cols = [c.text.strip() for c in row.find_elements(By.TAG_NAME, "td")]
                        if len(cols) == 5:
                            all_data.append(cols)
                except:
                    print(f"⚠️ No table found for {post_name}")
                    continue

                # Go back to main page to refresh state dropdown
                driver.get("https://www.indiatvnews.com/india-pin-codes")
                state_dropdown = wait.until(EC.presence_of_element_located((By.ID, "state")))
                states = Select(state_dropdown)
                states.select_by_index(s_index)
                time.sleep(2)

                district_dropdown = wait.until(EC.presence_of_element_located((By.ID, "district")))
                districts = Select(district_dropdown)
                districts.select_by_index(d_index)
                time.sleep(2)

                post_dropdown = wait.until(EC.presence_of_element_located((By.ID, "postoffice")))
                posts = Select(post_dropdown)

except Exception as e:
    print(f"Error: {e}")

finally:
    driver.quit()

# Save to CSV
if all_data:
    df = pd.DataFrame(all_data, columns=["Office", "Taluka", "District", "State", "Pincode"])
    df.to_csv("india_pincode_data.csv", index=False, encoding='utf-8-sig')
    print("✅ Data saved to india_pincode_data.csv")
else:
    print("⚠️ No data collected.")


