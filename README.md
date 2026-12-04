# 출근길 브리핑 봇 | Morning Briefing Bot

> 주가, 날씨, 오늘의 운세를 하나의 Slack 메시지로 전달하고, 자연어 질문에도 답하는 Python 기반 브리핑 봇입니다.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![Slack](https://img.shields.io/badge/Slack-Bolt-4A154B?logo=slack) ![Gemini](https://img.shields.io/badge/AI-Gemini-4285F4) ![GitHub Actions](https://img.shields.io/badge/GitHub-Actions-2088FF?logo=githubactions)

## 1. 프로젝트 소개

ROKEY 12기 파이썬 심화 보충반 프로젝트로, 외부 API에서 데이터를 수집하고 필요한 정보를 가공하여 Slack으로 전달하는 자동화 시스템을 구성합니다. 단순한 주가 조회에서 시작해 데이터 처리, 메시지 통합, 예약 실행, LLM Function Calling까지 단계적으로 확장하는 것이 목표입니다.

- 교육 기간: 2026.11.23 ~ 2026.12.04
- 개발 환경: Python 3.12, VS Code, Git/GitHub
- 프로젝트 기반: ROKEY 12기 심화 보충반 강의 및 실습 자료

## 2. 주요 기능

| 기능      | 설명                                       | 사용 방법                    |
| ------- | ---------------------------------------- | ------------------------ |
| 주가 조회   | Finnhub API로 종목의 현재가와 등락률 조회             | `/stock TSLA`            |
| 날씨 조회   | 기상청 단기예보를 가공해 기온, 강수확률, 우산 필요 여부 안내      | `@봇 오늘 우산 필요해?`          |
| 오늘의 운세  | 생일과 날짜를 이용해 하루 동안 동일한 별자리 운세 생성          | `@봇 오늘 운세 알려줘`           |
| 통합 브리핑  | 주가·날씨·운세를 하나의 메시지로 구성                    | `/briefing`              |
| 자동 발송   | GitHub Actions와 Incoming Webhook으로 예약 발송 | 평일 오전 06:30 (교육 기준, KST) |
| AI 질의응답 | Gemini가 질문에 필요한 함수를 선택하고 실행 결과를 바탕으로 답변  | `@봇 애플 주가 알려줘`           |

`/briefing`은 Slack에 해당 명령을 등록한 경우 사용할 수 있습니다. 봇 이름은 실제 생성한 앱 이름으로 바꿔 입력합니다.

### 출력 예시

아래는 메시지 형식을 설명하기 위한 가상의 예시이며 실제 조회 결과는 실행 시점에 따라 달라집니다.

```text
☀️ 출근길 브리핑

[날씨]
기온 2~13°C · 강수확률 최대 70%
☔ 우산 꼭 챙기세요.

[주가]
TSLA $412.30 ▼ -3.21 (-0.77%)

[오늘의 운세]
오늘은 작은 계획부터 실천해 보세요.
```

## 3. 기술 스택

| 기술 | 역할 |
|---|---|
| Python 3.12 | 애플리케이션 및 데이터 처리 |
| requests | HTTP GET/POST 요청 및 JSON 응답 처리 |
| python-dotenv | 로컬 환경 변수 로딩 |
| logging | 실행 상태와 오류 기록 |
| Slack Bolt / Socket Mode | 슬래시 명령과 멘션 이벤트 처리 |
| Slack Incoming Webhook | 브리핑 메시지 단방향 전송 |
| Finnhub API | 주가 데이터 수집 |
| 기상청 단기예보 API | 날씨 데이터 수집 |
| Gemini API | 자연어 질의응답 및 Function Calling (OpenAI 호환 REST API) |
| GitHub Actions | 예약 실행 및 자동 발송 |

## 4. 시스템 구조

```mermaid
flowchart TD
    U[Slack 사용자] -->|명령 또는 멘션| B[bot.py / Socket Mode]
    B -->|자유 질문| A[agent.py / Gemini API]
    B -->|주가 명령| S[stock.py]
    B -->|브리핑 명령| R[briefing.py]
    A -->|Function Calling| S
    A --> W[weather.py]
    A --> F[fortune.py]
    R --> S
    R --> W
    R --> F
    S --> H[Finnhub API]
    W --> K[기상청 API]
    G[GitHub Actions] --> P[send_briefing.py]
    P --> R
    P -->|Incoming Webhook| C[Slack 채널]
    B -->|답변| U
```

두 가지 실행 방식은 서로 독립적입니다. `bot.py`는 실행 중에만 명령과 멘션에 응답합니다. `send_briefing.py`는 한 번 실행하고 종료되며 GitHub Actions에서 예약 실행할 수 있습니다. 따라서 자동 브리핑은 개인 PC가 꺼져 있어도 발송되지만, 대화형 봇을 계속 사용하려면 별도로 상시 실행 환경이 필요합니다.

## 5. 프로젝트 디렉터리 구조

교육 자료의 최종 구성 기준이며, 회차별 실습 폴더와 점검 파일은 저장소에 포함된 경우에만 사용합니다.

```text
my_bot/
├── .github/
│   └── workflows/
│       └── briefing.yml       # 자동 발송 워크플로
├── app/
│   ├── __init__.py
│   ├── config.py              # 환경 변수 및 로깅
│   ├── stock.py               # 주가 조회 및 출력 형식
│   ├── weather.py             # 예보 수집 및 요약
│   ├── fortune.py             # 별자리 운세 생성
│   ├── briefing.py            # 통합 브리핑 생성
│   └── agent.py               # Gemini 호출 및 도구 실행
├── samples/                   # 날씨 테스트용 샘플 JSON
├── bot.py                     # Slack 명령 및 멘션 처리
├── send_briefing.py           # 웹훅 발송 진입점
├── requirements.txt           # 의존성 목록
├── .gitignore                 # Git 추적 제외 설정
└── README.md                  # 프로젝트 안내
```

## 6. 설치 및 실행 준비

### 6-1. 저장소 내려받기

Python 3.12와 Git을 설치합니다. GitHub 저장소의 **Code → HTTPS**에서 주소를 복사한 뒤 터미널에서 실행합니다.

```bash
git clone <복사한-저장소-URL> my_bot
cd my_bot
python --version
```

이후 모든 명령은 `my_bot` 루트에서 실행합니다.

### 6-2. 가상환경 및 라이브러리 설치

Windows PowerShell:

```powershell
python -m venv .py12_venv
.\.py12_venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS / Linux:

```bash
python3 -m venv .py12_venv
source .py12_venv/bin/activate
python -m pip install -r requirements.txt
```

PowerShell에서 활성화가 제한되면 ` .\.py12_venv\Scripts\python.exe -m pip install -r requirements.txt`처럼 인터프리터를 직접 지정할 수 있습니다. 실행 명령에도 동일한 인터프리터를 사용합니다.

필수 라이브러리는 `requests`, `python-dotenv`, `slack-bolt`입니다. Gemini 호출은 `requests`를 이용하므로 별도의 OpenAI SDK가 필요하지 않습니다.

### 6-3. API 키 발급

| 서비스 | 발급 방법 |
|---|---|
| [Finnhub](https://finnhub.io/) | 가입 후 Dashboard에서 API Key 복사 |
| [공공데이터포털](https://www.data.go.kr/) | `기상청_단기예보 조회서비스` 검색 → 활용신청 → 승인 확인 → 일반 인증키(Decoding) 복사 |
| [Slack API](https://api.slack.com/apps) | 앱 생성 후 Bot Token, App-Level Token, Webhook URL 발급 (7절 참고) |
| [Google AI Studio](https://aistudio.google.com/) | 로그인 후 Gemini API 키 발급 |

기상청 API 참고 문서의 격자 좌표 자료에서 원하는 지역의 X, Y 값을 찾습니다. 위도·경도가 아닌 기상청 격자 좌표를 사용합니다.

### 6-4. 환경 변수 설정

프로젝트 루트에 `.env` 파일을 생성하고 아래 내용을 복사한 뒤 자리표시자를 본인의 값으로 변경합니다.

```dotenv
FINNHUB_API_KEY=your_finnhub_key
KMA_SERVICE_KEY=your_decoding_key
NX=60
NY=127
MY_BIRTHDAY=03-21
MY_SYMBOLS=TSLA,AAPL

SLACK_BOT_TOKEN=xoxb-your-token
SLACK_APP_TOKEN=xapp-your-token
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/your-webhook
SLACK_STOCK_COMMAND=/stock
SLACK_BRIEFING_COMMAND=/briefing

GEMINI_API_KEY=your_gemini_key
LLM_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
LLM_MODEL=gemini-3.5-flash-lite
```

`NX`, `NY`, 생일(MM-DD), 종목(쉼표 구분)은 예시입니다. 모델 이름은 교육 자료 기준이며 사용 가능한 모델이 변경되면 AI Studio에서 확인하여 수정합니다.

> API 키, 토큰, 웹훅 URL은 비밀번호와 같습니다. 실제 값을 README나 소스 코드에 기록하지 않습니다.

## 7. Slack 앱 설정

### 7-1. 앱 생성 및 권한 설정

1. [Slack API 앱 관리](https://api.slack.com/apps)에서 **Create New App**을 선택합니다.
2. 앱 이름과 사용할 워크스페이스를 지정합니다.
3. **OAuth & Permissions → Bot Token Scopes**에 다음 권한을 추가합니다.

| 권한 | 용도 |
|---|---|
| `commands` | 슬래시 명령 수신 |
| `chat:write` | 봇 메시지 작성 |
| `app_mentions:read` | 봇 멘션 수신 |

4. **Install App**에서 워크스페이스에 설치하고 `xoxb-`로 시작하는 Bot User OAuth Token을 `.env`의 `SLACK_BOT_TOKEN`에 입력합니다.

### 7-2. Socket Mode 설정

1. **Basic Information → App-Level Tokens**에서 토큰을 생성하고 `connections:write` 권한을 지정합니다.
2. `xapp-`로 시작하는 토큰을 `SLACK_APP_TOKEN`에 입력합니다.
3. **Socket Mode**를 활성화합니다. 외부 공개 HTTP 서버 없이 Slack 이벤트를 수신할 수 있습니다.

### 7-3. 명령과 멘션 설정

1. **Slash Commands → Create New Command**에서 `/stock`과 `/briefing`을 등록합니다. Socket Mode에서는 Request URL을 비워 둡니다.
2. **Event Subscriptions → Enable Events**를 활성화합니다.
3. **Subscribe to bot events**에 `app_mention`을 추가하고 저장합니다.
4. 권한 변경 후 재설치 안내가 나오면 앱을 재설치합니다.
5. Slack 채널에서 `/invite @봇이름`으로 봇을 초대합니다.

공용 워크스페이스에서 명령 이름이 다르면 `.env`의 명령 설정도 동일하게 변경합니다.

### 7-4. Incoming Webhook 설정

1. 앱 관리의 **Incoming Webhooks**를 활성화합니다.
2. **Add New Webhook to Workspace**를 선택합니다.
3. 브리핑을 받을 채널을 지정하고 허용합니다.
4. 발급된 URL을 `.env`의 `SLACK_WEBHOOK_URL`에 입력합니다.

## 8. 실행 및 사용 방법

### 8-1. 개별 모듈 확인

```bash
python -m app.config
python -m app.stock
python -m app.weather
python -m app.fortune
python -m app.agent "오늘 우산 필요해?"
```

API를 사용하는 모듈에는 해당 인증키와 인터넷 연결이 필요합니다. `python app/stock.py` 대신 `python -m app.stock`으로 실행하면 프로젝트 패키지 경로를 기준으로 import할 수 있습니다.

### 8-2. 대화형 Slack 봇 실행

```bash
python bot.py
```

Slack에서 다음 명령을 입력합니다.

| 입력 예시 | 기대 결과 |
|---|---|
| `/stock TSLA` | 테슬라 주가 및 등락률 |
| `/stock aapl` | 대문자로 변환하여 애플 주가 조회 |
| `/briefing` | 설정된 종목·날씨·운세 브리핑 |
| `/briefing AAPL NVDA` | 지정한 종목의 브리핑 |
| `@봇 오늘 우산 필요해?` | 날씨 데이터를 활용한 AI 답변 |
| `@봇 오늘 운세 알려줘` | 운세 함수를 활용한 AI 답변 |

터미널에서 `Ctrl+C`를 누르면 봇이 종료됩니다.

### 8-3. 브리핑 미리보기 및 실제 발송

```bash
python send_briefing.py --dry-run
python send_briefing.py
```

첫 명령은 터미널 미리보기이며, 두 번째 명령은 지정된 Slack 채널에 실제 메시지 한 통을 보냅니다. 미리보기에도 데이터 조회용 API 키는 필요합니다.

## 9. GitHub Actions 자동 발송

### 9-1. Secrets 및 Variables 등록

GitHub 저장소의 **Settings → Secrets and variables → Actions**로 이동합니다.

**Secrets** (New repository secret):

| Name | Secret 값 |
|---|---|
| `FINNHUB_API_KEY` | Finnhub 인증키 |
| `KMA_SERVICE_KEY` | 기상청 Decoding 인증키 |
| `SLACK_WEBHOOK_URL` | Slack 웹훅 URL |

**Variables** (New repository variable):

| Name | 예시 값 |
|---|---|
| `NX` | `60` |
| `NY` | `127` |
| `MY_BIRTHDAY` | `03-21` |
| `MY_SYMBOLS` | `TSLA,AAPL` |

Secrets의 값에는 `.env`의 변수명이나 `=`를 포함하지 않습니다. 키 자체만 입력하고 앞뒤 공백과 줄바꿈을 제거합니다. 개인정보로 취급하고 싶은 설정값은 Secrets로 관리하고 워크플로 참조도 함께 변경합니다.

### 9-2. 워크플로 설정

`.github/workflows/briefing.yml`을 확인합니다. 아래는 교육 자료를 기반으로 구성한 예시입니다. 기존 파일이 있다면 전체를 덮어쓰기보다 설정을 비교합니다.

```yaml
name: morning-briefing

on:
  schedule:
    - cron: '30 6 * * 1-5'
      timezone: 'Asia/Seoul'
  workflow_dispatch:

jobs:
  send:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-python@v6
        with:
          python-version: '3.12'
      - run: python -m pip install requests python-dotenv
      - run: python send_briefing.py
        env:
          FINNHUB_API_KEY: ${{ secrets.FINNHUB_API_KEY }}
          KMA_SERVICE_KEY: ${{ secrets.KMA_SERVICE_KEY }}
          SLACK_WEBHOOK_URL: ${{ secrets.SLACK_WEBHOOK_URL }}
          NX: ${{ vars.NX || '60' }}
          NY: ${{ vars.NY || '127' }}
          MY_BIRTHDAY: ${{ vars.MY_BIRTHDAY || '03-21' }}
          MY_SYMBOLS: ${{ vars.MY_SYMBOLS || 'TSLA,AAPL' }}
```

한국 시간 기준 월~금 06:30 발송 설정입니다. UTC 방식으로 설정할 경우 `timezone` 줄을 제거하고 cron을 `30 21 * * 0-4`로 변경합니다. 예약 시각은 원하는 시간에 맞춰 수정할 수 있으며 GitHub 실행 상황에 따라 지연될 수 있습니다.

### 9-3. 수동 실행으로 검증

1. 워크플로 파일을 기본 브랜치에 커밋하고 push합니다.
2. GitHub **Actions → morning-briefing → Run workflow**를 선택합니다.
3. 실행 로그와 Slack 채널의 메시지를 확인합니다.
4. 수동 발송이 정상이라면 다음 예약 실행 결과를 확인합니다.

자동 브리핑에는 Slack Bot/App Token과 Gemini 키가 필요하지 않습니다. 이 워크플로는 대화형 봇을 상시 구동하는 용도가 아닙니다.

## 10. 핵심 구현 방식

### 데이터 수집 및 처리

`stock.py`는 Finnhub의 `/api/v1/quote`에 GET 요청을 보내고 JSON 응답에서 가격과 등락 정보를 추출합니다. `weather.py`는 기상청 단기예보의 `/getVilageFcst`를 호출하여 다음 네 단계로 데이터를 가공합니다.

1. 선별: 오늘 날짜의 예보만 선택합니다.
2. 변환: 문자열로 전달된 수치를 숫자로 변환합니다.
3. 검증: 기온의 비정상적인 값(-50~50°C 범위 밖)을 제외합니다.
4. 요약: 최저·최고 기온, 최대 강수확률 및 강수 형태를 정리합니다. 강수확률 60% 이상 등을 기준으로 우산 안내를 제공합니다.

기상청 발표 시각은 02·05·08·11·14·17·20·23시이며 발표 직후에는 데이터 반영 시간이 필요합니다. 오후에 조회하면 오늘 남은 시간 기준의 요약이 될 수 있습니다.

`fortune.py`는 생일로 별자리를 결정하고 날짜를 seed로 사용하여 같은 날에는 동일한 운세를 생성합니다. 운세는 외부 API가 아닌 프로그램 내부에서 생성하는 오락용 정보입니다.

### 오류 처리와 브리핑 통합

`briefing.py`의 `build_briefing()`은 주가, 날씨, 운세의 결과를 문자열로 조합합니다. `safe()`를 이용해 개별 섹션의 실패가 전체 브리핑 발송을 중단시키지 않도록 구성합니다. `send_briefing.py`는 웹훅으로 POST 요청을 보내고 HTTP 200과 응답 `ok`를 확인합니다.

### LLM Function Calling

AI가 직접 외부 API를 실행하는 것이 아니라 Python 코드에 등록된 함수를 선택하도록 구성합니다.

```mermaid
sequenceDiagram
    participant U as Slack 사용자
    participant B as Python 봇
    participant L as Gemini
    participant T as 등록된 함수
    U->>B: 오늘 우산 필요해?
    B->>L: 질문 + TOOLS
    L->>B: tool_calls (get_weather)
    B->>T: get_weather() 실행
    T->>B: 날씨 데이터
    B->>L: 기존 AI 메시지 + role: tool 결과
    L->>B: 자연어 답변
    B->>U: 스레드 답장
```

등록 도구는 `get_quote(symbol)`, `get_weather()`, `get_fortune()`입니다. AI의 도구 호출 요청을 받은 뒤 Python이 해당 함수를 실행하고 결과를 다시 전달합니다. Gemini의 `thought_signature` 보존을 위해 AI 응답 메시지를 임의로 재구성하지 않고 그대로 메시지 목록에 추가합니다.

## 11. 테스트 및 오류 해결

회차별 점검 파일이 저장소에 포함되어 있다면 다음 명령으로 실제 API 호출 없이 주요 로직을 점검할 수 있습니다.

```bash
python check_01_뼈대.py
python check_01_주가.py
python check_02.py
python check_03.py
python check_04.py
python check_05.py
```

교육 자료의 최종 통과 기준은 2차시 5/5, 3차시 20/20, 4차시 23/23, 5차시 24/24입니다. 이는 점검 목표이며 실제 실행 결과는 각자의 코드에서 확인해야 합니다. 샘플 JSON을 사용하는 테스트는 `samples/`의 데이터도 필요합니다.

| 증상 | 해결 방법 |
|---|---|
| `No module named 'app'` | 프로젝트 루트에서 `python -m app.모듈명` 실행 |
| `No module named 'slack_bolt'` | 가상환경 및 requirements 설치 확인 |
| `invalid_auth`, `missing_scope` | Slack 토큰 접두사, 권한, 앱 재설치 확인 |
| `SERVICE_KEY_IS_NOT_REGISTERED_ERROR` | 기상청 승인 상태, Decoding 키 확인 후 재시도 |
| `NO_DATA` | 예보 발표 시각 및 날짜 계산 확인 |
| `Invalid leading whitespace ... header value` | API 키의 앞뒤 공백, 줄바꿈, 중복된 변수명 제거 |
| Gemini `400` / `404` | API 키, 모델 이름, `thought_signature` 보존 여부 확인 |
| Gemini `429` | 호출 한도 확인 후 대기 및 재시도 |
| 멘션 응답 없음 | `bot.py` 실행, Socket Mode, 이벤트 구독, 채널 초대 확인 |
| Actions 실행 실패 | Secrets 이름과 값, Variables, 실행 로그 확인 |
| Actions 성공 후 메시지 미수신 | 웹훅 URL과 연결 채널, 개별 섹션 오류 로그 확인 |

## 12. 보안 및 운영 시 주의사항

`.gitignore`에 다음 항목을 포함합니다.

```gitignore
.env
.py12_venv/
.venv/
__pycache__/
*.pyc
```

실제 키를 커밋하기 전에 `git status`와 `git diff --cached`를 확인합니다. 이미 키가 추적되었다면 `git rm --cached .env`로 추적을 중단하고 커밋합니다. 이전 커밋에는 키가 남을 수 있으므로 노출된 키와 토큰은 폐기하고 재발급해야 합니다.

외부 API의 사용량 제한, 서비스 장애, 주가 데이터의 갱신 시점, 예보 발표 시각에 따라 결과가 달라질 수 있습니다. AI 응답은 참고용이며 실제 투자 판단이나 기상 안전 판단을 대신하지 않습니다.

## 13. 회차별 개발 과정

| 회차 | 학습 주제 | 프로젝트 적용 |
|---|---|---|
| 01 | API 이해와 활용 | HTTP 요청/응답, JSON, 환경 변수, 주가 조회 및 예외 처리 |
| 02 | Slack 봇 설정 | Socket Mode, 토큰 및 권한, `/stock` 명령 |
| 03 | 데이터 처리 | 기상청 예보 선별·변환·검증·요약, 날짜 기반 운세 |
| 04 | 브리핑 봇 제작과 배포 | 메시지 통합, 부분 실패 처리, GitHub Actions 예약 발송 |
| 05 | AI (LLM) API 활용 | Gemini REST API, Function Calling, Slack 멘션 응답 |

## 14. 참고 자료

- ROKEY 12기 파이썬 심화 보충반 강의자료 및 회차별 실습 README (김승아 강사)
- [Finnhub API 문서](https://finnhub.io/docs/api/quote)
- [공공데이터포털](https://www.data.go.kr/)
- [Slack API 문서](https://api.slack.com/)
- [Gemini API 문서](https://ai.google.dev/gemini-api/docs)
- [GitHub Actions 문서](https://docs.github.com/actions)

본 프로젝트는 ROKEY 교육용 실습 자료를 기반으로 구성되었습니다. 강의자료 및 배포 코드의 재배포는 해당 자료의 이용 조건을 따릅니다.
