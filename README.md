# 해리 오피스 · Haeri Office

해리 님의 4개 파트(입시·학원 / 블로그·클립 / 디자인·리틀리 / 알바·생활)를 한 화면에서 보는 모바일 웹앱 대시보드입니다.

**v19(2026-12-01)부터 비밀번호 잠금이 걸려 있습니다.** 일정·할 일·메모는 전부 AES-256-GCM 암호문으로만 들어 있고,
비밀번호를 넣어 복호화에 성공해야 화면이 그려집니다.

## 어떻게 잠겨 있나

- 키 유도 `PBKDF2-HMAC-SHA256`, 200,000회, salt 16바이트
- 암호화 `AES-256-GCM`, iv 12바이트(빌드마다 새로), 태그 128비트
- `index.html`에는 `ENCRYPTED_PAYLOAD`(암호문 + salt + iv)만 있습니다. 평문 데이터도, 비밀번호도 없습니다.
- 복호화는 브라우저의 Web Crypto API(`crypto.subtle.deriveKey` → `decrypt`)가 합니다. 서버로 아무것도 보내지 않습니다.
- **이 기기에서 기억하기**(기본 켜짐): 처음 한 번 넣으면 파생 키만 `localStorage`에 남겨, 아이폰 홈 화면 앱을 다시 열 때는 잠금 화면 없이 바로 열립니다. 비밀번호 자체는 저장하지 않습니다.
- 홈 화면 푸터의 **🔒 잠금** 버튼을 누르면 기억해 둔 키를 지우고 잠금 화면으로 돌아갑니다.
- 비밀번호를 잊으면 복구할 수 없습니다(암호문을 다시 만들어야 합니다).

## 파일

- `index.html` — 대시보드 + 잠금 화면. 상단 `ENCRYPTED_PAYLOAD`가 유일한 데이터 자리입니다.
- `assets/office-hero-cute.jpg` — 홈 상단 히어로 배너 (연분홍 `ㅊ` 클레이 캐릭터 · 1440×810 · 16:9)
- `assets/apple-touch-icon.png` — iOS 홈 화면 앱 아이콘 (`python3 tools/make-icons.py`로 일괄 재생성)
- `assets/apple-touch-icon-180.png` / `-512.png` / `assets/icon-192.png`, `assets/favicon-64.png` / `-32.png` — 아이콘 축소본
- `site.webmanifest` — 앱 이름 `해리 오피스`, 아이콘 192·1024
- `tools/make-icons.py` — 아이콘 재생성 스크립트
- `assets/office-floorplan*.png|jpg`, `office-map.jpg` — 이전 버전 오피스 맵(화면에는 안 씀)

## 매일 갱신하는 법 (아침 브리핑)

평문 데이터는 **이 저장소에 없다.** 저장소 밖 빌더 폴더에서 고치고 암호문만 다시 만든다.

```
work/haeri-office-builder/
  build_office.py            # 암호화 + index.html 페이로드 교체
  data/office_data.json      # 평문 데이터 (여기만 고치면 된다)
  private/passphrase.txt     # 비밀번호 (chmod 600, 저장소 밖)
  private/salt.bin           # 16바이트 salt (고정 — 바꾸면 기억해 둔 키가 무효가 된다)
```

1. `data/office_data.json` 수정
   - `meta.snapshot`(기준일, `YYYY-MM-DD`)·`meta.updated`(표기 시각)·`meta.liveLabel`·`meta.schSub`를 오늘 값으로
   - `say`·`stats`·`parts`·`rooms[].blocks`·`schedule`·`todo` 최신화
   - `todo[].id`는 고정 — 체크 상태가 기기(`localStorage`)에 저장되므로 바꾸면 체크가 풀린다
2. 빌드
   ```
   python3 work/haeri-office-builder/build_office.py --verify
   ```
   → `index.html`의 `ENCRYPTED_PAYLOAD`만 새로 써지고, 되읽어 복호화 검증까지 한다. `--verify`는 평문 누출 0건 검사.
3. 커밋·푸시 (`main` → GitHub Pages)

D-day 배지와 숫자는 `meta.snapshot`을 기준으로 자동 계산됩니다.

## 디자인

v14(2026-11-30, 해리 님이 직접 고른 `IMG_7946` 화면) 그대로입니다.
아이보리 화이트 바탕(`#FFFCFC`) + 한지 느낌의 핑크·라벤더·민트 그라데이션 광, 카드는 화이트에 파스텔 테두리.
포인트는 4개 파트 색 — 입시 블러쉬 핑크 `#E4688F` · 블로그 민트 `#4FC7A6` · 디자인 라벤더 `#A695D8` · 생활 피치 `#EFA06F`.
제목은 Jua(둥근 손글씨), 본문은 Pretendard.
v19 잠금 화면은 같은 팔레트(화이트 · 연분홍 · 민트)로, 앱 아이콘 배지 + `🔒 해리 오피스` + 비밀번호 입력 + `열기` 버튼만 둡니다.

## 공개 범위

일정과 업무 상태만 담았습니다. 상세 주소·전화번호·계좌·가족 실명은 넣지 않습니다.
v19부터는 그 내용도 암호문으로만 저장됩니다.
