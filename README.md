# 실습 시작본

이 폴더의 파일을 기존 `my_bot/`의 같은 위치로 복사하세요. `app/config.py` · `stock.py` · `weather.py` · `fortune.py`, `.env`, `.py12_venv`는 그대로 둡니다.

| 이 폴더의 파일 | 복사할 위치 | 언제 |
|---|---|---|
| `app/briefing.py` | `my_bot/app/briefing.py` (1차시 빈 파일을 덮어씀) | 실습 미션 ① |
| `send_briefing.py`, `check_04.py` | `my_bot/` | 실습 미션 ① |
| `bot.py` | `my_bot/bot.py` (2차시 파일을 **백업 후** 교체) | 실습 미션 ① |
| `.gitignore` | `my_bot/.gitignore` (교체) | 실습 미션 ② |
| `.github/` 폴더 | `my_bot/.github/` (**폴더째**) | 실습 미션 ② |

`.gitignore`와 `.github`은 이름이 점(.)으로 시작하는 숨김 항목입니다. 탐색기에서 안 보이면 VS Code 탐색기에서 끌어다 놓거나 "숨긴 항목 표시"를 켜세요.

`python check_04.py`는 처음에는 실패 힌트를 보여 줍니다. 미션 ① 후 미션 ① 항목 14개, 미션 ② 후 필수 `23/23`이 목표입니다. `.env.webhook.example`은 `.env`에 추가할 줄의 견본입니다. 자세한 내용은 [4차시 안내](../README.md)를 참고하세요.
