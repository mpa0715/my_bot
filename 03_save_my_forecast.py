"""내 동네 실제 예보를 받아 my_bot/samples/ 에 저장합니다.  (기상청 키 필요)

내 my_bot 폴더에서:  python 03차시_데이터처리/examples/03_save_my_forecast.py
먼저 할 일: app/weather.py 의 TODO(1)(2) (latest_base) 를 채우고, .env 에 KMA_SERVICE_KEY · NX · NY 추가
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))  # my_bot 의 app/ 을 찾을 수 있게

from app.config import get_env  # noqa: E402
from app.weather import fetch_forecast, latest_base  # noqa: E402

base_date, base_time = latest_base()
print("발표 시각:", base_date, base_time)
items = fetch_forecast(int(get_env("NX", "60")), int(get_env("NY", "127")))
if not items:
    print("받아 오지 못했습니다. 위 로그의 오류를 확인하세요. (활용 신청 직후라면 1~2시간 뒤 다시)")
else:
    out = Path("samples") / f"my_forecast_{base_date}_{base_time}.json"
    out.parent.mkdir(exist_ok=True)
    wrapped = {"response": {"header": {"resultCode": "00"}, "body": {"items": {"item": items}}}}
    out.write_text(json.dumps(wrapped, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(items)}개 항목 저장 → {out}")
