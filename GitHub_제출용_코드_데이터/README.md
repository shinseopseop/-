# 국내 장수 온라인게임의 급등 이후 흥행 지속성 분석

팀원: 20231436 신태섭 / 20231438 박준영 / 20231450 이태영

## 실행 방법
Python 3.10 이상에서 저장소 루트의 터미널을 열고 실행합니다.
```bash
python -m pip install -r requirements.txt
python analysis.py
```
한글 그래프를 위해 NanumGothic, 맑은 고딕 또는 Noto Sans CJK KR 등 한글 폰트를 설치합니다. output/에 그림 6개와 계산 결과 CSV 4개가 생성됩니다.

## 데이터 파일
- `annual_july.csv`: 2016~2022년 7월, 7게임 49건. PPT 공식 표시 10건 및 복원값 39건. 독립 재검증되지 않은 복원값을 포함합니다.
- `recent_monthly.csv`: 최근 월별 관측 14건 및 2025년 4월 결측 표시 2행. 행별 공식/2차 구분은 원 PPT에서 제공되지 않아 개별 등급을 임의 부여하지 않았습니다.
- `historical_monthly.csv`: 보완 보고서 부록 B의 과거 월별 관측 14건. 보고서에 수록된 값과 출처를 전사했습니다.
- `update_events.csv`: 업데이트 사건 6건의 게임 및 월. 전월, 당월, 다음 달 값은 월별 CSV에서 조회합니다.
- `sales.csv`: 2024~2025년 2게임의 점유율·시장 이용시간 비율·매출 증가율.

