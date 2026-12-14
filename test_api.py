import os, requests
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("API_KEY")
url = f"http://openapi.seoul.go.kr:8088/555563717850414739356247595150/json/bikeList/1/5/"

r = requests.get(url)
print(r.status_code)
data = r.json()
for s in data["rentBikeStatus"]["row"]:
    print(s["stationName"], s["parkingBikeTotCnt"], s["rackTotCnt"], s["shared"])