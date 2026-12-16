import os, sqlite3, requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
KEY = os.getenv("API_KEY")
DB = "bike.db"
AREAS = ["망원", "합정", "홍대"]

def fetch_all():
    """서울 전체 대여소를 1000개씩 나눠 받기"""
    rows, start = [], 1
    while True:
        url = f"http://openapi.seoul.go.kr:8088/555563717850414739356247595150/json/bikeList/{start}/{start+999}/"
        data = requests.get(url, timeout=10).json()
        page = data.get("rentBikeStatus", {}).get("row", [])
        rows += page
        if len(page) < 1000:      # 마지막 페이지
            break
        start += 1000
    return rows

def init_db(conn):
    conn.execute("""CREATE TABLE IF NOT EXISTS stations(
        station_id TEXT PRIMARY KEY, name TEXT, lat REAL, lon REAL, rack_cnt INTEGER)""")
    conn.execute("""CREATE TABLE IF NOT EXISTS snapshots(
        ts TEXT, station_id TEXT, bikes INTEGER, shared INTEGER)""")

def collect():
    ts = datetime.now().strftime("%Y-%m-%d %H:%M")
    mine = [r for r in fetch_all() if any(a in r["stationName"] for a in AREAS)]

    conn = sqlite3.connect(DB)
    init_db(conn)
    for r in mine:
        conn.execute("INSERT OR REPLACE INTO stations VALUES (?,?,?,?,?)",
            (r["stationId"], r["stationName"], float(r["stationLatitude"]),
             float(r["stationLongitude"]), int(r["rackTotCnt"])))
        conn.execute("INSERT INTO snapshots VALUES (?,?,?,?)",
            (ts, r["stationId"], int(r["parkingBikeTotCnt"]), int(r["shared"])))
    conn.commit()
    conn.close()
    print(ts, "저장:", len(mine), "곳")

if __name__ == "__main__":
    collect()