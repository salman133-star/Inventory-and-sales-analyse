import requests
import pandas as pd
from datetime import datetime 
import os 


def fetch_api_data(api_url):
  print("Fetching live data from internet... Please wait.")

  try:
    response = requests.get(api_url, timeout=5)
    response.raise_for_status()
    return response.json()
  except Exception as e:
    print(f"\n[ERROR] Could not fetch data: {e}")
    return None
def save_report(data):
  if data is None:
    print("No data recieved. Process stopped")
    return
  try:
     df = pd.DataFrame(data)
     today_date = datetime.now().strftime("%Y-%m-%d")
     folder_name = "Daily_Reports"
     filename = f"live_store_report_{today_date}.csv"
  # df[['title', 'price']].to_csv(filename, index=False)
  # print(f"Report successfully generated and saved as: {filename}")
     if not os.path.exists(folder_name):
       os.makedirs(folder_name)
     file_path = os.path.join(folder_name, filename)
     df[['title', 'price']].to_csv(file_path, index=False)
     print(f"[SUCCESS] Report successfully saved inside: {file_path}")
  except PermissionError:
    print("[ERROR] File is open in another program (Like Excel). Please close it and try again.")
  except KeyError:
    print("[ERROR] The API data formate changed. 'title' or 'price' columns are missing.")
  except Exception as e:
    print(f"[ERROR] An unexpected error occured: {e}")
if __name__ == "__main__":
    url = "https://fakestoreapi.com/products?Limit=5"
    fetched_data = fetch_api_data(url)
    save_report(fetched_data)
    

    
