

# 따릉이 체크!
가기 전에 확인하는 따릉이 — 망원·합정·홍대입구 대여소 실시간 현황 서비스

🔗 http://211.233.193.24

###
<img width="1458" height="789" alt="스크린샷 2026-12-21 오후 6 54 17" src="https://github.com/user-attachments/assets/6712c95e-2820-446c-98ac-443b1dd7b328" />

<img width="744" height="2145" alt="IMG_5057" src="https://github.com/user-attachments/assets/4dfb434a-6c49-41c0-9290-9d3700c2c908" />
(휴대폰 버전)


## 주요 기능
- 대여소 16곳 실시간 자전거 수 (지도 색상: 빨강 0대 / 주황 1~3대 / 초록 4대 이상)
- 출발 위치 기준 거리·도보 시간, 가까운 순 정렬
- 예약 버튼 (데모, 실제 예약 아님)

## 시스템 구조
서울 열린데이터 API → collector.py (cron, 10분) → SQLite → Flask(/api/latest) → 웹페이지
서버: 네이버 클라우드 (Ubuntu 24.04, gunicorn + systemd)


 파일 구성
| 파일 | 역할 |
|---|---|
| collector.py | API 수집, 재시도, DB 저장 |
| app.py | Flask 웹서버와 API |
| templates/index.html | 지도와 목록 화면 |

## 실행 방법 (로컬)
1. `python3 -m venv venv && source venv/bin/activate`
2. `pip install requests python-dotenv flask gunicorn`
3. `.env` 파일에 `API_KEY=서울열린데이터인증키`
4. `python collector.py` 로 데이터 수집 (여러 번 실행하면 누적)
5. `python app.py` → http://127.0.0.1:5001

## 수집 결과
- 기간: 2026-12-17 01:23 ~ 12-21 18:40 (약 4.7일)
- 632회 수집 × 16곳 = 총 10,128건
- 시간대별 평균: 새벽 4시 15.0대(최저) → 저녁 6~7시 18.3대(최고)
- 자전거가 가장 자주 바닥난 대여소
  1. 4216. 망원정 앞 — 155회 (약 25%)
  2. 182. 망원2빗물펌프장 앞 — 95회 (약 15%)
  3. 105. 합정역 5번출구 앞 — 57회 (약 9%)
    

## 데이터 출처
서울 열린데이터광장 — 서울시 공공자전거 실시간 대여정보 (bikeList)

## 서버 배포 (네이버 클라우드)
- Ubuntu 24.04, 공인 IP, ACG에서 22·80 포트 허용
- 수집: cron으로 10분마다 실행
  `*/10 * * * * cd /root/iot-project && venv/bin/python collector.py >> collect.log 2>&1`
- 웹: gunicorn을 systemd 서비스로 등록해 재부팅·SSH 종료 후에도 상시 동작
- API 응답 오류 시 3회 재시도 후 로그 기록

## 한계와 개선점
- https 적용 시 브라우저 GPS로 현재 위치 자동 사용
- 예약은 데모 기능 (실제 따릉이 예약 연동 없음)
- 쌓인 데이터로 대여소별 자전거 소진 시간 예측
- 수집 지역 확대

## AI 활용 내역
- 사용 도구: Claude
- 주제 선정과 시스템 설계(수집 주기, DB 구조) 아이디어를 함께 논의함
- collector.py, app.py, index.html의 코드 예시를 제공받아, 직접 수정·통합하고 맥과 서버에서 실행해 검증함
- 네이버 클라우드 서버 설정, cron·systemd 배포 절차 안내를 참고함
- API 응답 오류, Git 충돌, 지도 표시 오류 등 디버깅에 원인 파악 도움을 받음
- 대여소 지역, 화면 구성, 기능 선택, 발표 내용은 직접 결정함
