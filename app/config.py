"""[1회차] 설정 모듈: .env 읽기 + 로그 설정을 한곳에서 담당합니다.

TODO 3곳을 채운 뒤  python -m app.config  로 실행해 보세요.
"""
import logging
import os

from dotenv import load_dotenv
load_dotenv()

# TODO(2): 로그 설정. level 은 INFO, format 은 "시간 [심각도] 이름: 메시지" 모양으로.
#   힌트: logging.basicConfig(level=..., format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logging.basicConfig(level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
log = logging.getLogger(__name__)

def get_env(name: str, default: str | None = None) -> str:
    """환경 변수 값을 돌려줍니다. 값이 비어 있으면 RuntimeError 를 냅니다."""
    value = os.getenv(name, default)
    # TODO(3): value 가 None 이거나 "" 이면 RuntimeError(f"... {name} ...") 를 raise 하세요.
    if not value:
        raise RuntimeError(...)
    return value


if __name__ == "__main__":
    log = logging.getLogger("app.config")
    log.info("설정 모듈이 잘 동작합니다")
    log.warning("이건 경고 로그 예시입니다")
    log.error("이건 에러 로그 예시입니다")
