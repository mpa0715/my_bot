"""샘플 기상청 응답 구조 살펴보기.  키 없이 실행됩니다.

내 my_bot 폴더에서:  python 03차시_데이터처리/examples/02_explore_sample.py
"""
import json
from collections import Counter
from pathlib import Path
from pprint import pprint

# my_bot/samples 에 복사했으면 그 파일을, 아니면 03차시 exercise 폴더의 원본을 읽습니다.
candidates = [Path("samples/forecast_20261127.json"),
              Path(__file__).resolve().parents[1] / "exercise" / "samples" / "forecast_20261127.json"]
path = next(p for p in candidates if p.exists())
data = json.loads(path.read_text(encoding="utf-8"))

# 1) 바깥 구조: response → header / body → items → item  (1회차 '바깥부터 하나씩')
print("resultCode:", data["response"]["header"]["resultCode"])  # "00" 이면 정상
items = data["response"]["body"]["items"]["item"]
print("항목 수:", len(items))

# 2) 항목 하나는 이렇게 생겼습니다
print("\n첫 번째 항목:")
pprint(items[0])

# 3) 항목 코드(category)별 | 날짜별 개수 — Counter
print("\ncategory 별 개수:", Counter(it["category"] for it in items))
print("날짜별 개수     :", Counter(it["fcstDate"] for it in items))

# 4) 오늘 기온만 골라 숫자로 — 이상값이 보이나요?
temps = [float(it["fcstValue"]) for it in items
         if it["category"] == "TMP" and it["fcstDate"] == "20261127"]
print("\n오늘 기온:", temps)
print("이상값   :", [t for t in temps if not -50 <= t <= 50])
