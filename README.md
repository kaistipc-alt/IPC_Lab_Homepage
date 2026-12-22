# IPC Lab 홈페이지 (KAIST Integrated Power Circuit Lab)

이 저장소에 연구실 홈페이지의 모든 페이지와 내용이 들어 있습니다. 구글 사이트 "IPC Lab @ KAIST"는 여기 있는 페이지를 화면에 끼워 넣어(임베드) 보여 줍니다.

- 저장소: https://github.com/kaistipc-alt/IPC_Lab_Homepage
- 공개 주소: https://kaistipc-alt.github.io/IPC_Lab_Homepage/

**뉴스, 연구 과제, 논문 목록은 구글 시트가 아니라 이 저장소의 `_data/` 폴더 파일에서 관리합니다.** 프로그램을 설치할 필요 없이 GitHub 웹사이트에서 파일을 고치면 1~2분 뒤 홈페이지에 반영됩니다.

> 이 저장소는 공개(Public)입니다. 누구나 내용을 볼 수 있으니 내부 메모, 아직 발표하지 않은 과제, 개인 연락처는 넣지 마세요. 수정은 초대받은 사람만 할 수 있습니다.

---

## 1. 어디를 고치면 되나요?

| 바꾸고 싶은 것 | 고칠 파일 | 홈페이지 주소 |
| --- | --- | --- |
| 뉴스 | [`_data/news.yml`](_data/news.yml) | `/news/` |
| 연구 과제 (Current projects) | [`_data/projects.yml`](_data/projects.yml) | `/research-area-v3/` 아래쪽, 각 응용 분야 페이지 아래쪽 |
| 논문 (Journal, Conference) | [`_data/publications.yml`](_data/publications.yml) | `/publications/` |
| 갤러리 사진 | [`gallery/data.js`](gallery/data.js), 사진은 `gallery/photos/` | `/gallery/` (자세한 방법: [`gallery/README.md`](gallery/README.md)) |
| 구성원 | [`members/researchers/index.html`](members/researchers/index.html), 사진은 `images/` | `/members/researchers/` |
| Research Area 문구와 그림 | [`research-area-v3/HANDOVER.md`](research-area-v3/HANDOVER.md) 참고 | `/research-area-v3/` |

## 2. GitHub 웹에서 파일 고치는 법 (공통)

1. 위 표에서 파일 이름을 누릅니다.
2. 오른쪽 위 연필 아이콘(✏️ Edit this file)을 누릅니다.
3. 내용을 고칩니다. 기존 항목 하나를 통째로 복사해서 붙여 넣고 글자만 바꾸는 것이 가장 안전합니다.
4. 오른쪽 위 초록색 **Commit changes…** 를 누르고, 무엇을 바꿨는지 한 줄 적은 뒤 다시 **Commit changes** 를 누릅니다.
5. 1~2분 뒤 홈페이지를 새로고침해서 확인합니다.

**잘 반영됐는지 확인하기:** 저장소 위쪽 **Actions** 탭에 "pages build and deployment"가 초록색 ✓ 이면 반영된 것입니다. 빨간색 ✗ 이면 파일에 형식 오류가 있는 것이고, 이때 홈페이지는 바뀌기 전 상태로 그대로 남아 있으니 걱정하지 않아도 됩니다. 아래 "5. 오류가 났을 때"를 보세요.

**사진·로고 올리기:** 올릴 폴더로 들어가서 **Add file → Upload files** 로 파일을 끌어다 놓고 **Commit changes** 를 누릅니다. 파일 이름은 영문 소문자, 숫자, `-`만 쓰세요 (예: `2026-12-urp-award.jpg`).

## 3. 형식 규칙 (`.yml` 파일)

`.yml` 파일은 "이름: 값" 을 한 줄씩 적는 형식입니다. 네 가지만 지키면 됩니다.

1. 항목 하나는 `- ` (빼기 기호와 띄어쓰기)로 시작합니다.
2. 같은 항목에 속한 줄은 **띄어쓰기 두 칸**으로 줄을 맞춥니다. 탭(Tab) 키는 쓰지 마세요.
3. 글은 큰따옴표 `"…"` 로 감쌉니다. 글 안에 큰따옴표를 넣으려면 `\"` 로 씁니다.
4. `#` 로 시작하는 줄은 설명(메모)이라 홈페이지에 나오지 않습니다.

## 4. 항목별 사용법

### 뉴스 추가 (`_data/news.yml`)

파일 맨 위(설명 줄 바로 아래)에 붙여 넣습니다. 순서는 날짜에 따라 자동으로 정렬됩니다.

```yaml
- date: "2027-01"
  category: Award
  title: "Doyun receives the Best Paper Award"
  text: "Doyun received the Best Paper Award at ... Congrats, Doyun!"
```

| 이름 | 필수 | 설명 |
| --- | --- | --- |
| `date` | ✓ | `"연도-월"` 형식 (예: `"2027-01"`) |
| `category` | ✓ | `Award`, `Journal`, `Conference`, `People`, `Research`, `Collaboration`, `Recognition`, `Service` 중 하나 (새 이름도 쓸 수 있습니다) |
| `title` | ✓ | 목록에 나오는 제목 |
| `text` | ✓ | 눌렀을 때 나오는 본문 |
| `highlight` | | `true` 로 적으면 페이지 위쪽 강조 카드에 나옵니다. 강조 항목 중 최신 3개만 보입니다. |
| `summary` | | 강조 카드에 보일 짧은 요약. 없으면 본문 전체가 나옵니다. |
| `event`, `event_details` | | 강조 카드 아래쪽에 보일 행사 이름과 날짜·장소 (예: `"APEC 2027"`, `"Mar 07–11, 2027 · New Orleans, LA"`) |
| `image`, `image_alt` | | 사진 경로와 사진 설명. 사진은 `news/images/` 에 올리고 `image: "news/images/파일이름.jpg"` 처럼 적습니다. |

강조 카드 예시:

```yaml
- date: "2027-03"
  category: Conference
  title: "Dongjin presents at APEC 2027"
  text: "Dongjin presented ... Congrats, Dongjin!"
  highlight: true
  summary: "Dongjin presented his work on VRMs for AI accelerators at APEC 2027."
  event: "APEC 2027"
  event_details: "Mar 07–11, 2027 · New Orleans, LA"
```

뉴스를 잠시 숨기려면 그 항목의 모든 줄 앞에 `# ` 을 붙이면 됩니다.

### 과제 추가 (`_data/projects.yml`)

위에 있을수록 먼저 나옵니다. 넣고 싶은 위치에 붙여 넣으세요.

```yaml
- title: "Next-generation magnetic components for electric vehicles"
  partner: "Hyundai Motor Company"
  partner_short: "Hyundai"
  logo: "hyundai.png"
  app: "ev"
  start: "2027.03"
  end: ""
  status: ongoing
```

| 이름 | 설명 |
| --- | --- |
| `title` | 과제 이름 (영문) |
| `partner` | 기관 전체 이름 |
| `partner_short` | 짧은 이름. 로고가 없을 때 로고 자리에 글자로 나옵니다. |
| `logo` | [`research-area-v3/assets/partners/`](research-area-v3/assets/partners/) 폴더 안 파일 이름. 새 로고는 이 폴더에 올립니다. 비워 두면(`""`) 글자로 나옵니다. |
| `app` | 응용 분야: `ai` (AI Datacenter), `ev` (Electric Vehicles), `humanoids`, `rf` (RF Systems), `wpt` (Wireless Power Transfer). 적으면 그 분야 페이지에도 나옵니다. 비워 두면 메인 페이지에만 나옵니다. |
| `area` | `app` 을 비워 둘 때 메인 목록에 붙일 분야 이름 (예: `"Digital Twin"`) |
| `start`, `end` | 기간 (예: `"2025.10"`). 끝나는 날짜가 없으면 `""` 로 두면 "Since 2025.10" 처럼 나옵니다. |
| `status` | `ongoing` (진행 중) 또는 `completed` (완료). 완료된 과제는 "Completed projects" 접기 안에 들어갑니다. |

### 논문 추가 (`_data/publications.yml`)

`journals:` (저널) 또는 `conferences:` (학회) 목록의 맨 위에 붙여 넣습니다. J29, C44 같은 번호는 연도와 월 순서로 자동으로 매겨지니 적지 않습니다.

```yaml
  - title: "Hybrid Switched-Capacitor Architectures for AI Accelerators"
    authors: "D. Chae, ..., and J. Baek"
    venue: "IEEE Transactions on Power Electronics"
    year: 2027
    month: 1
    link: "https://doi.org/10.1109/..."
```

| 이름 | 설명 |
| --- | --- |
| `title`, `authors`, `venue` | 제목, 저자, 게재지 또는 학회 이름 |
| `year`, `month` | 발행 연도와 월(숫자). 월을 모르면 `0` (그해 맨 아래에 나옵니다) |
| `link` | 논문 주소 (DOI 등). 없으면 `""` |
| `badges` | 선택. 수상 표시 등. 예: `badges: ["Best Paper Award", "Highlighted Paper"]` |
| `image` | 선택. 대표 그림. `publications/images/` 에 올리고 `image: "publications/images/파일이름.png"` |

논문 목록에서 굵게 표시되는 연구실 구성원 이름은 구성원 페이지(`members/researchers/`)에 있는 이름을 자동으로 사용합니다.

## 5. 오류가 났을 때

Actions 탭에서 빨간 ✗ 를 누르면 오류가 난 파일과 줄 번호가 나옵니다. 대부분 다음 중 하나입니다.

- 띄어쓰기 칸 수가 다른 줄과 맞지 않음 → 위아래 줄과 칸을 맞춥니다.
- 큰따옴표가 하나 빠졌거나, 글 안의 큰따옴표를 `\"` 로 쓰지 않음.
- 탭 키로 들여쓰기 함 → 띄어쓰기 두 칸으로 바꿉니다.

고치기 어려우면 저장소의 **History** (시계 아이콘)에서 바로 전 상태를 확인하고 같은 내용으로 되돌리면 됩니다.

## 6. 구글 사이트와 연결

구글 사이트의 각 페이지에는 "삽입 → URL(임베드)" 로 아래 주소가 들어가 있습니다.

| 구글 사이트 페이지 | 넣는 주소 |
| --- | --- |
| News | https://kaistipc-alt.github.io/IPC_Lab_Homepage/news/ |
| Research Area | https://kaistipc-alt.github.io/IPC_Lab_Homepage/research-area-v3/ |
| Publications | https://kaistipc-alt.github.io/IPC_Lab_Homepage/publications/ |
| Gallery | https://kaistipc-alt.github.io/IPC_Lab_Homepage/gallery/ |
| Members | https://kaistipc-alt.github.io/IPC_Lab_Homepage/members/ (하위 페이지: `principal-investigator/`, `researchers/`) |

내용만 바뀌는 수정은 구글 사이트를 건드릴 필요가 없습니다.

## 7. 폴더 구조

```
_data/            뉴스·과제·논문 내용 (여기만 고치면 됨)
data/             _data 파일을 홈페이지용 JSON으로 바꾸는 틀 (고치지 않음)
news/             News 페이지
publications/     Publications 페이지
research-area-v3/ Research Area 페이지 (현재 사용 중)
research area/    예전 Research Area (보관용)
members/          구성원 페이지
gallery/          갤러리 페이지와 사진
images/           구성원 사진
tools/            페이지를 다시 만드는 스크립트와 예전 구글 시트·Apps Script 코드 (보관용)
tests/            자동 점검 스크립트
```

GitHub Pages 설정: Settings → Pages → Source 는 "Deploy from a branch", Branch 는 `main` / `(root)` 입니다.
