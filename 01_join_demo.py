"""여러 기능의 결과를 한 통의 메시지로 합치기.  키 & 토큰 없이 실행됩니다(테스트용)

내 my_bot 폴더에서:  python 04차시_브리핑봇/examples/01_join_demo.py
"""


def fake_weather():
    return "기온 2~13°C | 강수확률 최대 70% | 강수 비 → 우산 꼭 챙기세요 ☔"


def fake_stock(symbol):
    if symbol == "XXXX":
        raise ValueError("없는 종목")  # 일부러 실패하는 기능
    return f"{symbol} $412.30 ▼ -3.21 (-0.77%)"


def safe(make, fallback):
    """하나가 실패해도 나머지는 보낸다"""
    try:
        return make()
    except Exception as e:
        print(f"  (로그) 실패한 섹션: {e}")
        return fallback


# 1) 섹션을 리스트에 차례로 모으고  2) "\n".join 으로 한 번에 합칩니다
symbols = ["TSLA", "XXXX", "AAPL"]
lines = ["☀️ 11월 30일(월) 출근길 브리핑", "", "*🌦 날씨*", fake_weather(), "", "*📈 주가*"]
lines += [safe(lambda s=s: fake_stock(s), f"{s} 조회 실패") for s in symbols]
print("\n".join(lines))

# 3) 요일 구하기: date.weekday() 는 월요일 0 ~ 일요일 6
from datetime import date  # noqa: E402

print("\n2026-11-30 의 요일:", "월화수목금토일"[date(2026, 11, 30).weekday()])
