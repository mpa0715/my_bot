"""데이터 다룰 때 자주 쓰는 한 줄 코드 10개.  토큰 · 키 없이 실행됩니다.

내 my_bot 폴더에서:  python 03차시_데이터처리/examples/01_oneliners.py
참고: https://jjeongil.tistory.com/3337
"""
from collections import Counter
from pathlib import Path
from pprint import pprint


def show(no, title, value):
    print(f"[{no:>2}] {title:<22} → {value!r}")


# 1. 중첩 리스트 펼치기: for 를 '왼쪽부터' 읽습니다 (바깥 for → 안쪽 for)
matrix = [[1, 2], [3, 4], [5]]
flat = [x for row in matrix for x in row]
show(1, "펼치기 (flatten)", flat)

# 2. 임시 변수 없이 값 교환: 오른쪽 튜플 (b, a) 를 먼저 만든 뒤 나눠 담음
a, b = 1, 2
a, b = b, a
show(2, "값 교환 (swap)", (a, b))

# 3. 파일을 줄 단위 리스트로 (실무에서는 with 또는 pathlib + encoding)
memo = Path("memo.txt")
memo.write_text("첫 줄\n둘째 줄\n셋째 줄\n", encoding="utf-8")
with open(memo, encoding="utf-8") as f:          # with: 파일을 자동으로 닫음
    lines = f.read().splitlines()
show(3, "파일 줄 읽기 (with)", lines)
show(3, "파일 줄 읽기 (pathlib)", memo.read_text(encoding="utf-8").splitlines())
memo.unlink()                                     # 연습용 파일 삭제

# 4. 빈도수: Counter 는 dict 처럼 쓰면서 개수를 세 줍니다
words = ["TSLA", "AAPL", "TSLA", "NVDA", "TSLA"]
show(4, "가장 많이 나온 값", Counter(words).most_common(1))
show(4, "AAPL 개수", Counter(words)["AAPL"])

# 5. 뒤집기: [시작:끝:간격] 에서 간격 -1
show(5, "문자열 뒤집기", "python"[::-1])
show(5, "리스트 뒤집기", [1, 2, 3][::-1])
nums = [10, 20, 30, 40, 50]
show(5, "슬라이싱 nums[1:4]", nums[1:4])     # 끝 인덱스 4 는 포함하지 않음
show(5, "슬라이싱 nums[-2:]", nums[-2:])     # 뒤에서 2개
show(5, "슬라이싱 nums[::2]", nums[::2])     # 2칸씩 건너뛰기

# 6. 조건식(삼항 연산자): 값이 '둘 중 하나'일 때만
pop = 70  # 강수확률
show(6, "조건식", "우산 챙기기" if pop >= 60 else "우산 필요 없음")

# 7. 연쇄 비교: -50 <= temp and temp <= 50 과 같음
temp = 23
show(7, "연쇄 비교 (23도)", -50 <= temp <= 50)
show(7, "연쇄 비교 (104도)", -50 <= 104 <= 50)

# 8. join: 문자열만 합칠 수 있으므로 숫자는 map(str, ...)
show(8, "숫자 합치기", ", ".join(map(str, [1, 2, 3])))
show(8, "여러 줄 메시지", "\n".join(["• 날씨", "• 주가"]))

# 9. pprint: 복잡한 dict 구조를 보기 좋게
print("[ 9] pprint")
pprint({"symbol": "TSLA", "quote": {"c": 412.3, "d": -3.21, "dp": -0.77, "h": 420.1,
                                    "l": 405.0, "o": 410.2, "pc": 415.51}}, width=40)

# 10. 이스터에그: 주석을 풀고 하나씩 실행해 보세요
# from __future__ import braces   # SyntaxError: not a chance
# import antigravity              # 브라우저에서 xkcd 만화가 열림
# import this                     # 파이썬의 철학 (The Zen of Python)
print("[10] 이스터에그는 주석을 풀어서 직접 실행해 보세요")
