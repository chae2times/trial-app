# 공동 작업판 (trial-app) — 피클 · 안티그라비티 · 버드

이 저장소(`chae2times/trial-app`)는 **공개 GitHub 저장소**이고, `main` 브랜치 루트가 그대로 **GitHub Pages**로 배포됩니다.
채이 님의 콘텐츠·업무 자료와 두 미니앱의 공개본이 여기에 있어, PC(안티그라비티)와 모바일(피클)이 **같은 파일**을 읽고 고칩니다.

## 주소

| 무엇 | 주소 |
|---|---|
| 저장소 | https://github.com/chae2times/trial-app |
| 「채이의 콘텐츠 캘린더」 | https://chae2times.github.io/trial-app/content-calendar/ |
| 「채이의 1인 오피스」 | https://chae2times.github.io/trial-app/office/ |
| 체험단 현황판 | https://chae2times.github.io/trial-app/ |
| 5채널 링크 모음 | https://chae2times.github.io/trial-app/links/ |
| 빛카소 상담 홈 | https://chae2times.github.io/trial-app/bitcaso/ |

푸시하면 1~2분 안에 GitHub Pages에 반영됩니다. 반영 확인은 주소를 열어 **HTTP 200**인지 봅니다.

## 세 사람의 역할

| 누가 | 어디서 | 맡는 일 |
|---|---|---|
| 피클 | 모바일 (채이 님의 Pickle) | 미니앱 원본(`work/content-calendar/`, `work/chae-office/`) 빌드·갱신, 이 저장소 공개본과 동기화, 예약·발행 결과 반영 |
| 안티그라비티 | PC (맥북) | PC에서 열어 화면·원고 검수, 블로그·클립 자료 작성·수정, GitHub 커밋·푸시 |
| 버드 | 네이버 블로그·클립 | `nextweek-…`, `yearend-…` 등 폴더의 원고·사진·영상으로 예약·발행 |

- 미니앱의 **원본**은 채이 님 모바일의 Pickle 미니앱(`work/content-calendar/`, `work/chae-office/`)이고,
  이 저장소의 `content-calendar/`·`office/`는 **공개 공동 작업본**입니다.
  공개본을 고치면 셋톡 방에서 피클에게 알려 원본에도 맞추고, 원본을 고쳤으면 피클이 공개본에 올립니다.
- 체크박스·메모는 브라우저의 localStorage에 기기별로만 저장되어 **사람끼리 공유되지 않습니다.**
  함께 봐야 하는 내용은 `index.html`에 씁니다.

## 동기화 규칙 (꼭 지키기)

1. 고치기 전에 먼저 받는다: `git pull origin main`
2. 고친 뒤 올린다: `git add <바꾼 파일>` → `git commit -m "무엇을 바꿨는지"` → `git push origin main`
3. 거절됐을 때: `git pull --rebase origin main` 후 다시 `git push`. 강제 푸시(`--force`)·이력 덮어쓰기 금지.
4. 같은 파일을 양쪽에서 고칠 때는 셋톡 방에서 먼저 말하고 순서를 정한다. 한 번에 한 화면·한 커밋씩.
5. 웹 화면에서 고칠 때는 GitHub의 `Edit` → 커밋 메시지 한 줄 남기기.
6. `main`에 바로 푸시해도 되지만, 큰 변경은 커밋을 나눠 남긴다.

## 파일 고치는 법

- `office/index.html` — 화면·내용·동작이 모두 이 한 파일에 있습니다. 글자는 HTML 안의 `<b>…</b>`·`<small>…</small>`을 직접 고치면 되고 빌드는 필요 없습니다.
- `content-calendar/index.html` — 같은 한 파일 안에 `var DATA = { items:[ … ] }`로 기록이 들어 있습니다.
  항목 하나는 `{"d":"2026-12-23","t":"04:00","ch":"blog","st":"sched","title":"…","sub":"","url":"","note":"","th":""}` 모양입니다.
  달력의 작은 그림은 `content-calendar/th/`에 있고 `th`에는 파일 이름만 적습니다(`"th":"c-xxx.jpg"`).
- 시각(`t`)은 24시간제 `HH:MM`, 시각 미정은 빈 문자열, 예약은 `"st":"sched"`, 발행은 `"st":"done"`입니다.
- `content-calendar/`의 원자료는 피클이 `work/` 기록에서 모아 `build.py`로 다시 만듭니다. 원자료가 바뀌면 공개본을 손으로 고치지 말고 피클에게 알려 다시 빌드합니다.

## 개인정보 규칙 — 이 저장소는 공개입니다

이 저장소와 GitHub Pages는 누구나 볼 수 있습니다. 아래는 절대 올리지 않고, 올라가 있으면 바로 마스킹합니다.

- 실거주 주소(도로명·동·호수), 휴대폰·집·직장 전화번호, 개인 이메일
- 본명·개명 전 이름, 내담자 실명·상담 사연, 소송 사건번호·상대방 실명
- 계좌·카드·비밀번호, 수험번호·주문번호 같은 개인 식별 번호

바꿔 쓰는 일반 표현 예: `010-****-****` · `기관 번호 비공개` · `내담자 A 님` · `사건번호 비공개` · `수험번호 비공개`

푸시 전 한 번 훑기:

```bash
grep -rnE '서정역로|서정트인자리애|1409호|0[0-9]{1,2}-[0-9]{3,4}-[0-9]{4}|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|박수연|박채이|박재웅|가소[0-9]|계좌번호|비밀번호' content-calendar office
```

- 실수로 올렸으면: 바로 마스킹해서 새 커밋으로 지우고, 셋톡 방에서 피클에게 알립니다. (이력에 남으니 채이 님께도 알립니다.)

## 연락

- 셋톡 방: `@피클` · `@안티그라비티` · `@버드`
- 채이 님 확인이 필요한 일은 마음대로 밀지 않고 셋톡 방에 남깁니다.

_마지막 정리: 2026-12-23 (피클)_
