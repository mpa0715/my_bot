"""[1회차 실습] TODO(1)~(4) 를 채우세요.  점검: python check_01.py

[1회차] Finnhub API 로 실시간 주가를 받아 오고, 실패해도 멈추지 않게 만듭니다.

흐름:  get_quote("TSLA")  →  dict 또는 None  →  format_quote(...)  →  사람이 읽는 문장
실행해 보기:  python -m app.stock
"""
import logging

import requests

from app.config import get_env

log = logging.getLogger(__name__)
QUOTE_URL = "https://finnhub.io/api/v1/quote"


def get_quote(symbol: str = "TSLA") -> dict | None:
    """주가 정보를 dict 로 돌려줍니다. 어떤 이유로든 실패하면 None 을 돌려줍니다."""
    try:
        # TODO(1): requests.get 으로 QUOTE_URL 을 호출하세요.
        #   params  = {"symbol": symbol.upper()}
        #   headers = {"X-Finnhub-Token": get_env("FINNHUB_API_KEY")}
        #   timeout = 5
        # res = requests.get(QUOTE_URL, params=...,
        #                    headers=..., timeout=5)
        res = requests.get(
            QUOTE_URL,
            params={"symbol": symbol.upper()},                        # ?symbol=TSLA
            headers={"X-Finnhub-Token": get_env("FINNHUB_API_KEY")},  # 키는 헤더에
            timeout=5,
            )
        # ① 상태 코드 확인
        # TODO(2): 상태 코드가 401 이면 log.error(...) 후 None,
        #          429 이면 log.warning(...) 후 None 을 돌려주세요.
        # if res.status_code == 401: # ① 상태 코드
        #     log.error("키 오류 (401)"); return None
        # if res.status_code == 429:
        #     log.warning("한도 초과 (429)"); return None
        if res.status_code == 401:
            log.error("API 키가 잘못되었습니다 (401)")
            return None
        if res.status_code == 429:
            log.warning("요청이 너무 많습니다 (429). 잠시 후 다시 시도하세요")
            return None
        res.raise_for_status()  # 그 밖의 4xx/5xx 는 여기서 예외로 바뀝니다
        # ② 본문(JSON) 확인
        data = res.json()
    except requests.exceptions.Timeout:
        log.error("응답 시간 초과")
        return None
    except requests.exceptions.RequestException as e:  # 인터넷 끊김, 5xx 등
        log.error("접속 실패: %s", e)
        return None
    except RuntimeError as e:  # .env 에 키가 없음
        log.error(e)
        return None

    # ③ 값 검증: 없는 종목이면 200 인데도 c(현재가)가 0 으로 옵니다
    # TODO(3): data 가 비었거나 data.get("c") 가 None 또는 0 이면
    #          log.warning("%s 종목 데이터가 없습니다", symbol) 후 None 을 돌려주세요.
    if not data or data.get("c") in (None, 0): # ③
        log.warning("데이터 없음"); return None
    return {"symbol": symbol.upper(), "price": data["c"],
            "change": data["d"], "percent": data["dp"]}


def format_quote(q: dict | None) -> str:
    """get_quote 결과를 한 줄 메시지로 바꿉니다.  예) TSLA $412.30 ▼ -3.21 (-0.77%)"""
    if q is None:
        return "주가 정보를 가져오지 못했어요. 잠시 후 다시 시도해 주세요."
    # TODO(4-1): 변동액 q["change"] 가 0 이상이면 "▲", 아니면 "▼"  (조건식 한 줄)
    arrow = "▲" if q["change"] >= 0 else "▼"
    # TODO(4-2): 서식을 완성하세요.  목표: TSLA $412.30 ▼ -3.21 (-0.77%)
    #   가격은 천 단위 쉼표 + 소수 둘째 자리(:,.2f), 변동액·변동률은 부호 표시(:+.2f)
    # return f"{q['symbol']} ${q['price']} {arrow} {q['change']} ({q['percent']}%)"
    return f"{q['symbol']} ${q['price']:,.2f} {arrow} {q['change']:+.2f} ({q['percent']:+.2f}%)"

if __name__ == "__main__":
    print(format_quote(get_quote("TSLA")))
