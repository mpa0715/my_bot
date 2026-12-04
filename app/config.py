
import logging
import os

from dotenv import load_dotenv
load_dotenv()

logging.basicConfig(level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
log = logging.getLogger(__name__)

def get_env(name: str, default: str | None = None) -> str:
    """환경 변수 값을 돌려줍니다. 값이 비어 있으면 RuntimeError 를 냅니다."""
    value = os.getenv(name, default)
    if not value:
        raise RuntimeError(f"환경 변수 {name}이 설정되지 않았습니다.")
    return value


if __name__ == "__main__":
    log = logging.getLogger("app.config")
    log.info("설정 모듈이 잘 동작합니다")
    log.warning("이건 경고 로그 예시입니다")
    log.error("이건 에러 로그 예시입니다")
