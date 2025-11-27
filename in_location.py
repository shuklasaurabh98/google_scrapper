from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select,WebDriverWait
from bs4 import BeautifulSoup
import pandas as pd
import time

data_rows = []
headers = ['state','district','post_office','office_name','taluka','pincode','city']
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("https://www.indiatvnews.com/india-pin-codes")
time.sleep(3)

# step1:- select state options
state_dropdown = wait.until(EC.presence_of_element_located((By.ID,"stateselection")))
state_options = state_dropdown.find_elements(By.TAG_NAME,"option")

for state in state_options[1:]:
    state_name = state.text.strip()
    if not state_name:
        continue

    print(f"Processing state: {state_name}")
    state.click()
    time.sleep(2)


    # step2:- each state select one destrict
    district_dropdown = wait.until(EC.presence_of_element_located((By.ID,"selectiondistrict")))
    district_options = district_dropdown.find_elements(By.TAG_NAME,"option")

    for district in district_options[1:]:
        district_name = district.text.strip()
        if not district_name:
            continue

        print(f"Processing district: {district_name}")
        district.click()
        time.sleep(2)



        # step3:- each district select one postoffice
        # postoffice_dropdown = wait.until(EC.presence_of_element_located((By.ID,"postoffice")))
        # postoffice_options = postoffice_dropdown.find_elements(By.TAG_NAME,"option")
        wait.until(EC.presence_of_element_located((By.XPATH, "//select[@id='postoffice']")))
        postoffice_dropdown = driver.find_element(By.XPATH, "//select[@id='postoffice']")
        postoffice_options = postoffice_dropdown.find_elements(By.TAG_NAME, "option")

        # for postoffice in postoffice_options[1:]:
        #     postoffice_name = postoffice.text.strip()
        #     if not postoffice_name:
        #         continue
        for i in range(1, len(postoffice_options)):
            try:
                wait.until(EC.presence_of_element_located((By.XPATH, "//select[@id='postoffice']")))
                postoffice_dropdown = driver.find_element(By.XPATH, "//select[@id='postoffice']")
                postoffice_options = postoffice_dropdown.find_elements(By.TAG_NAME, "option")
                postoffice = postoffice_options[i]
                postoffice_name = postoffice.text.strip()
                if not postoffice_name:
                    continue


                print(f"Processing postoffice: {postoffice_name}")
                postoffice.click()
                time.sleep(2)

                # step 4: parse
                soup = BeautifulSoup(driver.page_source, 'html.parser')
                table = soup.find('table')
            # table = soup.find('tableouter')
            # taluka = pincode = city = ''
                if table:
                    rows = table.find_all('tr')[1:]
                    for row in rows:
                        cols = row.find_all('td')
                        if len(cols) >= 5:
                            postoffice_name = cols[0].text.strip()
                            taluka = cols[1].text.strip()
                            district = cols[2].text.strip()
                            pincode = cols[3].text.strip()
                            city = cols[4].text.strip()

                    # data_rows.append([state_name,district_name,postoffice_name,taluka,pincode,city])
                            data_rows.append([state_name,district_name,postoffice_name, taluka, pincode, city])
                            print(f"Added: {postoffice_name} - {pincode} ")
            except Exception as e:
                pass

        # reset postoffice
        try:
            wait.until(EC.presence_of_element_located((By.XPATH, "//select[@id='postoffice']")))
            postoffice_dropdown = driver.find_element(By.XPATH,"//select[@id='postoffice']")
            postoffice_dropdown.find_element(By.XPATH,".//option[@value = '']").click()
            time.sleep(2)
        except Exception as e:
            pass
    
    # reset district
    district_dropdown = driver.find_element(By.ID,"selectiondistrict")
    district_dropdown.find_element(By.XPATH,"//option[@value = '']").click()
    time.sleep(2)
# reset state
state_dropdown = driver.find_element(By.ID,"stateselection")
state_dropdown.find_element(By.XPATH,"//option[@value = '']").click()

driver.quit()

# with open('location_detail.csv','w',newline='',encoding='utf-8') as csvfile:
#     writer = csv.writer(csvfile)
#     writer.writerow(headers)
#     writer.writerow(data_row)

df = pd.DataFrame(data_rows, columns=headers)
df.to_csv("location_detail.csv",index=False)
print("All data saved into location_detail.csv")



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait, Select
# from selenium.webdriver.support import expected_conditions as EC
# from bs4 import BeautifulSoup
# import pandas as pd
# import time

# # Setup
# driver = webdriver.Chrome()
# wait = WebDriverWait(driver, 15)
# driver.get("https://www.indiatvnews.com/india-pin-codes")
# time.sleep(3)

# headers = ['state', 'district', 'office_name', 'taluka', 'pincode', 'city']
# data_rows = []

# # STEP 1: select all states
# state_dropdown = wait.until(EC.presence_of_element_located((By.ID, "stateselection")))
# state_options = state_dropdown.find_elements(By.TAG_NAME, "option")

# for s_idx in range(1, len(state_options)):
#     state_dropdown = driver.find_element(By.ID, "stateselection")
#     state_options = state_dropdown.find_elements(By.TAG_NAME, "option")

#     state = state_options[s_idx]
#     state_name = state.text.strip()
#     if not state_name:
#         continue

#     print(f"\n🟢 Processing state: {state_name}")
#     state.click()
#     time.sleep(2)

#     # STEP 2: select all districts
#     wait.until(EC.presence_of_element_located((By.ID, "selectiondistrict")))
#     district_dropdown = driver.find_element(By.ID, "selectiondistrict")
#     district_options = district_dropdown.find_elements(By.TAG_NAME, "option")

#     for d_idx in range(1, len(district_options)):
#         district_dropdown = driver.find_element(By.ID, "selectiondistrict")
#         district_options = district_dropdown.find_elements(By.TAG_NAME, "option")

#         district = district_options[d_idx]
#         district_name = district.text.strip()
#         if not district_name:
#             continue

#         print(f"   🔹 District: {district_name}")
#         district.click()

#         # Wait for postoffice dropdown to load options
#         wait.until(lambda d: len(d.find_elements(By.XPATH, "//select[@id='postoffice']/option")) > 1)
#         time.sleep(1)

#         # STEP 3: select all post offices
#         postoffice_dropdown = driver.find_element(By.ID, "postoffice")
#         postoffice_options = postoffice_dropdown.find_elements(By.TAG_NAME, "option")

#         for p_idx in range(1, len(postoffice_options)):
#             try:
#                 # Re-fetch dropdown and options each time to avoid stale list
#                 wait.until(EC.presence_of_element_located((By.ID, "postoffice")))
#                 postoffice_dropdown = driver.find_element(By.ID, "postoffice")
#                 postoffice_options = postoffice_dropdown.find_elements(By.TAG_NAME, "option")
                
#                 if p_idx >= len(postoffice_options):
#                     break  # if index exceeds current list, exit loop
                
#                 postoffice = postoffice_options[p_idx]
#                 postoffice_name = postoffice.text.strip()
#                 if not postoffice_name:
#                     continue

#                 print(f"      🏤 Post Office: {postoffice_name}")
#                 postoffice.click()

#                 # wait for table to appear
#                 wait.until(EC.presence_of_element_located((By.TAG_NAME, "table")))
#                 soup = BeautifulSoup(driver.page_source, "html.parser")
#                 table = soup.find("table")

#                 if table:
#                     rows = table.find_all("tr")[1:]
#                     for row in rows:
#                         cols = row.find_all("td")
#                         if len(cols) >= 5:
#                             office_name = cols[0].text.strip()
#                             taluka = cols[1].text.strip()
#                             district = cols[2].text.strip()
#                             pincode = cols[3].text.strip()
#                             city = cols[4].text.strip()

#                             data_rows.append([state_name, district_name, office_name, taluka, pincode, city])
#                             print(f"         ➕ Added: {office_name} ({pincode})")

#             except Exception as e:
#                 print(f"⚠️ Error processing postoffice: {e}")
#                 continue

#         # ✅ Reset postoffice dropdown safely
#         try:
#             post_select = Select(wait.until(EC.presence_of_element_located((By.ID, "postoffice"))))
#             post_select.select_by_index(0)
#             wait.until(lambda d: d.find_element(By.ID, "postoffice").get_attribute("value") in ["", None])
#             time.sleep(1)
#         except Exception as e:
#             print("⚠️ Reset postoffice failed:", e)

#         # ✅ Reset district dropdown
#         try:
#             dist_select = Select(wait.until(EC.presence_of_element_located((By.ID, "selectiondistrict"))))
#             dist_select.select_by_index(0)
#             wait.until(lambda d: len(d.find_elements(By.XPATH, "//select[@id='postoffice']/option")) <= 1)
#             time.sleep(1)
#         except Exception as e:
#             print("⚠️ Reset district failed:", e)

#     # ✅ Reset state dropdown
#     try:
#         state_select = Select(wait.until(EC.presence_of_element_located((By.ID, "stateselection"))))
#         state_select.select_by_index(0)
#         wait.until(lambda d: d.find_element(By.ID, "stateselection").get_attribute("value") in ["", None])
#         time.sleep(1)
#     except Exception as e:
#         print("⚠️ Reset state failed:", e)

# # close browser
# driver.quit()

# # save results
# df = pd.DataFrame(data_rows, columns=headers)
# df.to_csv("location_detail.csv", index=False, encoding='utf-8')
# print("\n✅ All data saved to location_detail.csv")





