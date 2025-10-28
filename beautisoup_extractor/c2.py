import requests
import csv
import pandas as pd

url = "https://api.scrapingdog.com/amazon/product"
params = {
    "api_key": "68e774079e88f5ce3cb81fff",
    "domain": "com",
    "asin": "B00AP877FS"
}

response = requests.get(url, params=params)

if response.status_code == 200:
    data = response.json()
    print(data)
    # fieldnames = list(data[0].keys())         # yha csv module se data fill karne ka tarika hai lekin abhi isme error aa raha ha.
    with open("data.csv", 'w') as file:
        writer = csv.writer(file)
        writer.writerow(data.keys())
        writer.writerow(data.values())

    # df = pd.DataFrame(data)
    # df.to_csv('data.csv', index=False)

else:
    print(f"Request failed with status code {response.status_code}")

