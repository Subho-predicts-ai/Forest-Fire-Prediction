import requests

API_KEY = "6effa0d01290f50acea5c8384461e32e"

url = (
    f"https://firms.modaps.eosdis.nasa.gov/api/area/csv/"
    f"{API_KEY}/VIIRS_SNPP_NRT/68,6,98,38/1"
)

r = requests.get(url)

print("Status:", r.status_code)

if r.status_code == 200:

    with open("data/fires_raw.csv", "w", encoding="utf-8") as f:
        f.write(r.text)

    print("Saved data to data/fires_raw.csv")

else:
    print("Error:")
    print(r.text)