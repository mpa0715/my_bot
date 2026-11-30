"""한국 시간(KST) 예약 시각 → GitHub Actions cron 두 가지 표기.  키 없이 실행됨.

내 my_bot 폴더에서:  python 04차시_브리핑봇/examples/02_cron_helper.py 06:30
"""
import sys

DAYS = "일월화수목금토"  # cron 요일: 0=일 1=월 ... 6=토


def to_cron(kst_hhmm: str) -> None:
    hour, minute = (int(x) for x in kst_hhmm.split(":"))
    print(f"한국 시간 월~금 {hour:02d}:{minute:02d} 에 보내려면\n")
    print("① timezone 을 함께 쓰기 (추천)")
    print(f'    - cron: "{minute} {hour} * * 1-5"')
    print('      timezone: "Asia/Seoul"\n')
    utc = hour - 9
    if utc >= 0:
        print("② UTC 로 바꿔 쓰기 (timezone 줄이 없으면 UTC 기준)")
        print(f'    - cron: "{minute} {utc} * * 1-5"      # 같은 날 {utc:02d}:{minute:02d} UTC')
    else:
        utc += 24  # 9시 전이면 UTC 로는 '전날' → 요일도 하루 앞당김 (월~금 → 일~목)
        print("② UTC 로 바꿔 쓰기 (timezone 줄이 없으면 UTC 기준)")
        print(f'    - cron: "{minute} {utc} * * 0-4"      # 전날 {utc:02d}:{minute:02d} UTC, 요일도 하루 앞으로')
        print(f"      → 한국 월요일 {hour:02d}:{minute:02d} = UTC {DAYS[0]}요일 {utc:02d}:{minute:02d}")
    print("\nTIP 정각(:00)은 전 세계 예약이 몰려 늦어지기 쉬워요. 06:30 같이 정각을 피해서 쓰세요.")


if __name__ == "__main__":
    to_cron(sys.argv[1] if len(sys.argv) > 1 else "06:30")
