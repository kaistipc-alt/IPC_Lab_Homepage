# IPC Lab 홈페이지 관리 안내서

KAIST Integrated Power Circuit Lab 홈페이지(https://ipc.kaist.ac.kr)를 관리하는 방법입니다. 처음 맡은 사람도 이 문서만 보고 고칠 수 있게 썼습니다.

- 저장소: https://github.com/kaistipc-alt/IPC_Lab_Homepage (연구실 공용 GitHub 계정 `kaistipc-alt`)
- 저장소가 만드는 페이지 주소: https://kaistipc-alt.github.io/IPC_Lab_Homepage/

> 이 저장소는 공개(Public)입니다. 누구나 내용을 볼 수 있으니 내부 메모, 아직 발표하지 않은 과제, 개인 연락처는 넣지 마세요. 수정은 초대받은 사람만 할 수 있습니다.

## 0. 먼저 알아둘 것: 홈페이지는 두 곳으로 이루어져 있습니다

| 곳 | 무엇이 들어 있나 | 고치는 방법 |
| --- | --- | --- |
| **구글 사이트** "IPC Lab @ KAIST" | 전체 틀(메뉴, 표지), 표지의 모집 안내 문구, Contact 페이지(모집 공지) | 구글 사이트 편집 화면에서 직접 수정 ([7장](#7-표지의-모집-안내-문구-구글-사이트), [8장](#8-contact-페이지와-모집-공지-구글-사이트)) |
| **이 GitHub 저장소** | 뉴스, 과제, 논문, 멤버, 갤러리, Research Area. 구글 사이트가 이 페이지들을 화면 안에 끼워 넣어(임베드) 보여 줍니다. | 저장소의 파일을 수정 ([1](#1-뉴스)~[6장](#6-갤러리)) |

**구글 시트는 더 이상 쓰지 않습니다.** 2026-12-22까지는 뉴스·과제·논문을 구글 시트 "IPC Lab 뉴스 관리"로 관리했지만, 지금은 모두 이 저장소의 `_data/` 폴더 파일로 옮겼습니다. 예전 시트는 백업으로만 남아 있고, 시트를 고쳐도 홈페이지는 바뀌지 않습니다.

### 한눈에 보기

| 바꾸고 싶은 것 | 어디서 | 방법 | 난이도 |
| --- | --- | --- | --- |
| [뉴스](#1-뉴스) | [`_data/news.yml`](_data/news.yml) | GitHub 웹에서 직접 수정 | 쉬움 |
| [Research Area의 현재 과제](#2-research-area의-현재-과제-current-projects) | [`_data/projects.yml`](_data/projects.yml) | GitHub 웹에서 직접 수정 | 쉬움 |
| [논문 (Publication)](#3-논문-publication) | [`_data/publications.yml`](_data/publications.yml) | GitHub 웹에서 직접 수정 | 쉬움 |
| [멤버 정보 수정](#4-멤버-정보-수정) | [`members/researchers/index.html`](members/researchers/index.html) | GitHub 웹에서 글자만 수정, 또는 AI에게 요청 | 보통 |
| [멤버 추가·졸업 처리](#5-멤버-추가와-졸업-처리) | 위 파일 + `images/` | AI에게 요청 (프롬프트 제공) | 보통 |
| [갤러리](#6-갤러리) | [`gallery/data.js`](gallery/data.js) + `gallery/photos/` | AI에게 요청 (프롬프트 제공) | 보통 |
| [표지의 모집 안내 문구](#7-표지의-모집-안내-문구-구글-사이트) | 구글 사이트 Home | 구글 사이트 편집 | 쉬움 |
| [Contact, 모집 공지](#8-contact-페이지와-모집-공지-구글-사이트) | 구글 사이트 Contact | 구글 사이트 편집 | 쉬움 |
| [Research Area 문구·그림](#9-research-area-문구와-그림) | `research-area-v3/` | AI에게 요청 | 어려움 |

"공지사항" 전용 페이지는 따로 없습니다. 연구실 소식은 [뉴스](#1-뉴스)에, 모집 공지는 [표지 문구](#7-표지의-모집-안내-문구-구글-사이트)와 [Contact 페이지](#8-contact-페이지와-모집-공지-구글-사이트)에 올립니다.

---

## 공통 A. GitHub 웹에서 파일 고치는 법

프로그램 설치 없이 브라우저만 있으면 됩니다. `kaistipc-alt` 계정(또는 초대받은 본인 계정)으로 로그인한 상태여야 합니다.

1. 고칠 파일을 엽니다 (위 표의 파일 이름을 누르면 됩니다).
2. 오른쪽 위 **연필 아이콘(Edit this file)** 을 누릅니다.
3. 내용을 고칩니다. **기존 항목 하나를 통째로 복사해서 붙여 넣고 글자만 바꾸는 것**이 가장 안전합니다.
4. 오른쪽 위 초록색 **Commit changes…** 를 누르고, 무엇을 바꿨는지 한 줄 적은 뒤 다시 **Commit changes** 를 누릅니다.
5. 1~2분 뒤 홈페이지를 새로고침(Ctrl+F5)해서 확인합니다.

**반영됐는지 확인:** 저장소 위쪽 **Actions** 탭의 맨 위 줄 "pages build and deployment"가 초록색 ✓ 이면 반영된 것입니다. 빨간색 ✗ 이면 파일 형식이 틀린 것이고, 이때 홈페이지는 **바뀌기 전 상태로 그대로** 남아 있으니 당황하지 않아도 됩니다. [10장](#10-문제가-생겼을-때)을 보세요.

**사진·로고 올리기:** 올릴 폴더로 들어가서 **Add file → Upload files** 로 파일을 끌어다 놓고 **Commit changes** 를 누릅니다. 파일 이름은 영문 소문자, 숫자, `-` 만 쓰세요 (예: `2027-01-urp-award.jpg`).

### `.yml` 파일 형식 규칙 (뉴스·과제·논문 공통)

"이름: 값" 을 한 줄씩 적는 형식입니다. 네 가지만 지키면 됩니다.

1. 항목 하나는 `- ` (빼기 기호와 띄어쓰기)로 시작합니다.
2. 같은 항목에 속한 줄은 위아래 줄과 **띄어쓰기 칸 수를 똑같이** 맞춥니다. 탭(Tab) 키는 쓰지 마세요.
3. 글은 큰따옴표 `"…"` 로 감쌉니다. 글 안에 큰따옴표를 넣으려면 `\"` 로 씁니다.
4. `#` 로 시작하는 줄은 메모라서 홈페이지에 나오지 않습니다. 항목을 잠시 숨기려면 그 항목의 모든 줄 앞에 `# ` 을 붙입니다.

## 공통 B. AI에게 맡기는 법

멤버 추가나 갤러리처럼 코드와 사진을 함께 다뤄야 하는 일은 AI에게 맡기는 편이 빠르고 안전합니다.

- **추천 도구:** [Claude Code](https://claude.ai/code) (웹). GitHub 계정을 연결하고 `kaistipc-alt/IPC_Lab_Homepage` 저장소를 선택한 뒤, 아래 각 장의 프롬프트를 복사해 `[ ]` 부분만 채워서 보내면 됩니다. 사진은 대화창에 함께 첨부합니다.
- **저장소에 연결할 수 없는 AI(일반 채팅)를 쓸 때:** 프롬프트와 함께 **고칠 파일의 내용 전체**를 붙여 넣고, AI가 준 결과를 [공통 A](#공통-a-github-웹에서-파일-고치는-법) 방법으로 직접 붙여 넣습니다. 사진 크기 조정도 AI에게 부탁한 뒤 내려받아 올립니다.
- 어떤 프롬프트든 끝에 이 문장을 붙이면 좋습니다: `작업 전에 저장소의 README.md를 읽고 그 규칙을 따라 줘. 요청한 부분 외에는 바꾸지 마.`

---

## 1. 뉴스

- 페이지: `/news/` (구글 사이트 Home 화면 아래쪽에 보입니다)
- 고칠 파일: [`_data/news.yml`](_data/news.yml)

![뉴스 페이지](docs/images/news.jpg)

| 그림 번호 | 파일에서의 이름 | 설명 |
| --- | --- | --- |
| ① | `highlight: true` | 위쪽 강조 카드. 강조 표시한 뉴스 중 최신 3개만 나옵니다. |
| ② | `category` | 분류. `Award`, `Journal`, `Conference`, `People`, `Research`, `Collaboration`, `Recognition`, `Service` 중 하나 (새 이름도 쓸 수 있습니다) |
| ③ | `title` | 제목 |
| ④ | `summary` | 강조 카드용 짧은 요약. 없으면 본문(`text`) 전체가 나옵니다. |
| ⑤ | `event`, `event_details` | 강조 카드 아래 행사 이름과 날짜·장소 (선택) |
| ⑥ | `date`, `category`, `title` | 연도별 목록의 한 줄. 누르면 본문(`text`)이 열립니다. |

**추가하기:** 파일 맨 위 설명 줄(`#`) 바로 아래에 붙여 넣습니다. 순서는 날짜에 따라 자동 정렬됩니다.

```yaml
- date: "2027-01"
  category: Award
  title: "Doyun receives the Best Paper Award"
  text: "Doyun received the Best Paper Award at ... Congrats, Doyun!"
```

강조 카드로 올리고 사진도 넣는 예:

```yaml
- date: "2027-03"
  category: Conference
  title: "Dongjin presents at APEC 2027"
  text: "Dongjin presented ... Congrats, Dongjin!"
  highlight: true
  summary: "Dongjin presented his work on VRMs for AI accelerators at APEC 2027."
  event: "APEC 2027"
  event_details: "Mar 07–11, 2027 · New Orleans, LA"
  image: "news/images/2027-03-apec.jpg"
  image_alt: "Dongjin presenting at APEC 2027"
```

- `date` 는 반드시 `"연도-월"` 형식입니다 (예: `"2027-01"`).
- 사진은 먼저 `news/images/` 폴더에 올린 다음 `image` 에 경로를 적습니다. 가로 1200px 이하 JPG를 권장합니다.
- **수정·삭제:** 같은 파일에서 해당 항목의 글자를 고치거나 항목 전체(`- date:` 부터 다음 `- date:` 전까지)를 지웁니다.

## 2. Research Area의 현재 과제 (Current projects)

- 페이지: `/research-area-v3/` 아래쪽 "Current projects", 그리고 각 응용 분야 상세 페이지 아래쪽
- 고칠 파일: [`_data/projects.yml`](_data/projects.yml)

![과제 목록](docs/images/projects.jpg)

| 그림 번호 | 파일에서의 이름 | 설명 |
| --- | --- | --- |
| ① | `logo` | [`research-area-v3/assets/partners/`](research-area-v3/assets/partners/) 폴더 안 로고 파일 이름. 새 기관이면 로고를 이 폴더에 먼저 올립니다. 비워 두면(`""`) `partner_short` 글자가 대신 나옵니다. |
| ② | `title` | 과제 이름 (영문) |
| ③ 파란 글자 | `app` 또는 `area` | 응용 분야. `app` 은 `ai`, `ev`, `humanoids`, `rf`, `wpt` 중 하나이고, 적으면 그 분야 상세 페이지에도 나옵니다. 해당 분야가 없으면 `app: ""` 로 두고 `area: "Digital Twin"` 처럼 표시할 글자를 적습니다. |
| ③ 회색 글자 | `partner` | 기관 전체 이름 |
| ④ | `start`, `end` | 기간. `end` 가 `""` 이면 "Since 2025.03" 으로 나옵니다. |
| ⑤ | `status: completed` | 완료된 과제는 이 접기 안으로 들어갑니다. 진행 중은 `status: ongoing`. |

**추가하기:** 위에 있을수록 먼저 나옵니다. 넣고 싶은 위치에 붙여 넣으세요.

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

- **과제가 끝났을 때:** 지우지 말고 `status: completed` 로 바꾸고 `end` 를 적습니다.
- 공개해도 되는 과제만 적으세요. 기업 과제는 이름과 로고 공개 허락을 먼저 확인합니다.

## 3. 논문 (Publication)

- 페이지: `/publications/`
- 고칠 파일: [`_data/publications.yml`](_data/publications.yml)

![논문 페이지](docs/images/publications.jpg)

| 그림 번호 | 파일에서의 이름 | 설명 |
| --- | --- | --- |
| ① | `journals:` / `conferences:` | 파일이 두 목록으로 나뉘어 있습니다. 저널은 `journals:` 아래, 학회는 `conferences:` 아래에 넣습니다. |
| ② | `year` | 연도 버튼은 자동으로 만들어집니다 (2027년 논문을 넣으면 2027 버튼이 생깁니다). |
| ③ | (자동) | J29, C44 같은 번호는 연도·월 순서로 자동으로 매겨지니 적지 않습니다. |
| ④ | `title`, `link` | 제목. `link` 가 있으면 누를 수 있는 링크가 됩니다. |
| ⑤ | `authors` | 저자. 구성원 페이지에 있는 이름은 자동으로 굵게 표시됩니다. |
| ⑥ | `venue` | 저널 또는 학회 이름 |

**추가하기:** 해당 목록(`journals:` 또는 `conferences:`)의 맨 위에 붙여 넣습니다. **앞의 띄어쓰기(두 칸, 네 칸)를 그대로** 지켜 주세요.

```yaml
  - title: "Hybrid Switched-Capacitor Architectures for AI Accelerators"
    authors: "D. Chae, ..., and J. Baek"
    venue: "IEEE Transactions on Power Electronics"
    year: 2027
    month: 1
    link: "https://doi.org/10.1109/..."
```

- `month` 는 발행 월(숫자)입니다. 모르면 `0` (그해 맨 아래에 나옵니다).
- 수상 표시(선택): `    badges: ["Best Paper Award", "Highlighted Paper"]`
- 대표 그림(선택): `publications/images/` 에 그림을 올리고 `    image: "publications/images/파일이름.png"`
- 특허는 홈페이지에 표시하지 않습니다.

## 4. 멤버 정보 수정

- 페이지: `/members/researchers/` (교수님 페이지는 `/members/principal-investigator/`)
- 고칠 파일: [`members/researchers/index.html`](members/researchers/index.html), 사진은 [`images/`](images/)

![멤버 페이지](docs/images/members.jpg)

| 그림 번호 | 파일에서 찾을 곳 | 설명 |
| --- | --- | --- |
| ① | `src="../../images/이름.webp"` | 사진. `images/` 폴더의 파일 (세로형 800×1000px WebP) |
| ② | `<div class="member-name">` | 이름 |
| ③ | `<div class="member-degree">` | 과정 (`Ph.D. Student`, `M.S. Student`, `Undergraduate Student` 등) |
| ④ | `<div class="member-research">` | 연구 분야 |
| ⑤ | `<a class="member-email" …>` | 이메일. **두 군데**(`href="mailto:…"` 와 화면에 보이는 글자)를 같이 고칩니다. |
| ⑥ | `<h2 class="section-title">` | 구역: Ph.D. Students / Master Students / Undergraduate Students / Alumni |

**글자만 바꿀 때 (연구 분야, 이메일 등):** 파일을 열고 편집 화면에서 Ctrl+F로 그 사람 이름을 찾습니다. `<!-- 이름 -->` 표시 아래가 그 사람의 카드입니다. 꺾쇠 `< >` 안은 건드리지 말고 그 사이의 글자만 고칩니다.

**사진만 바꿀 때:** 새 사진을 세로형 800×1000px WebP로 만들어 **다른 파일 이름**(예: `doyun-gu-2027.webp`)으로 `images/` 에 올리고, 파일에서 `src="../../images/…"` 의 이름을 새 이름으로 바꿉니다. 같은 이름으로 덮어쓰면 방문자 브라우저에 예전 사진이 남을 수 있습니다. 사진 변환이 어렵다면 아래 프롬프트를 쓰세요.

**AI에게 맡길 때**

```text
IPC Lab 홈페이지 저장소(kaistipc-alt/IPC_Lab_Homepage)의 members/researchers/index.html 에서
[이름] 의 정보를 수정해 줘.
- 바꿀 내용: [예: 연구 분야를 "Magnetics"로 / 과정을 "Ph.D. Student"로 / 이메일을 xxx@kaist.ac.kr 로]
- (사진을 바꾸는 경우) 첨부한 사진을 얼굴이 가운데 오도록 세로 4:5 비율로 잘라 800×1000px WebP로 만들고,
  images/ 폴더에 새 파일 이름으로 저장한 뒤 그 사람 카드의 src 를 새 파일로 바꿔 줘.
이메일은 mailto 주소와 화면 글자 두 군데를 모두 바꿔 줘. 다른 사람의 카드는 건드리지 마.
작업 전에 저장소의 README.md를 읽고 그 규칙을 따라 줘.
끝나면 node tests/member-photos.cjs 를 실행해서 통과하는지 확인하고 main 브랜치에 올려 줘.
```

함께 넘길 것: 대상 이름, 바꿀 내용, (사진 변경 시) 새 사진 파일.

## 5. 멤버 추가와 졸업 처리

같은 파일 [`members/researchers/index.html`](members/researchers/index.html) 을 고칩니다. 카드 하나가 40줄쯤 되는 코드라서 AI에게 맡기는 것을 권합니다.

**새 멤버 추가 프롬프트**

```text
IPC Lab 홈페이지 저장소(kaistipc-alt/IPC_Lab_Homepage)에 새 구성원을 추가해 줘.
- 영문 이름: [Gildong Hong]
- 구역: [Ph.D. Students / Master Students / Undergraduate Students 중 하나]
- 과정 표기: [Ph.D. Student / M.S. Student / Undergraduate Student]
- 연구 분야: [예: Electric Vehicles]
- 이메일: [gildong@kaist.ac.kr]
- 사진: 첨부한 파일

할 일:
1. 첨부 사진을 얼굴이 가운데 오도록 세로 4:5 비율로 잘라 800×1000px WebP로 만들어
   images/[gildong-hong].webp 로 저장해 줘 (파일 이름은 영문 소문자와 - 만).
2. members/researchers/index.html 에서 해당 구역의 마지막 카드(<article class="member-card"> … </article>)를
   그대로 복사해 그 뒤에 붙이고, 주석(<!-- 이름 -->), 사진 경로, alt, photo-fallback, 이름, 과정, 연구 분야,
   이메일(mailto 주소와 화면 글자 두 군데)을 새 사람 정보로 바꿔 줘. 구조와 class 는 그대로 둬.
3. 다른 사람의 카드는 건드리지 마.
작업 전에 저장소의 README.md를 읽고 그 규칙을 따라 줘.
끝나면 node tests/member-photos.cjs 를 실행해서 통과하는지 확인하고 main 브랜치에 올려 줘.
```

함께 넘길 것: 증명사진 느낌의 정면 사진 1장(세로형, 가로 800px 이상), 영문 이름, 과정, 연구 분야, 공개할 이메일.

멤버를 추가하면 [뉴스](#1-뉴스)에도 "Welcome to IPC Lab, …" 한 줄을 올리는 것이 관례입니다.

**직접 할 때:** 파일에서 같은 구역 마지막 사람의 `<!-- 이름 -->` 부터 `</article>` 까지를 복사해서 바로 아래에 붙여 넣고, 이름(4군데), 사진 파일 이름, 과정, 연구 분야, 이메일(2군데)을 바꿉니다. 사진은 `images/` 에 올립니다.

**졸업·과정 변경 프롬프트**

```text
IPC Lab 홈페이지 저장소(kaistipc-alt/IPC_Lab_Homepage)의 members/researchers/index.html 에서
[이름] 을 [아래 중 하나를 골라 적기] 처리해 줘.
(가) 졸업: 현재 구역에서 카드를 지우고, 맨 아래 Alumni 목록(<ul class="alumni-list">)에 기존 항목과 같은 형식으로
     "<li>[이름]: [진로, 예: Samsung Electronics] <a href="mailto:[이메일]">[[이메일]]</a></li>" 를 추가.
     이메일을 공개하지 않으려면 <a> 부분은 빼 줘.
(나) 과정 변경: 카드를 [Master Students] 구역에서 [Ph.D. Students] 구역 맨 뒤로 옮기고 과정 표기를 [Ph.D. Student] 로 변경.
다른 사람의 카드는 건드리지 마. 작업 전에 저장소의 README.md를 읽고 그 규칙을 따라 줘.
끝나면 node tests/member-photos.cjs 를 실행해서 통과하는지 확인하고 main 브랜치에 올려 줘.
```

교수님 페이지(`members/principal-investigator/index.html`, 경력은 `members/principal-investigator-career/index.html`)도 같은 방식으로, 바꿀 문장을 정확히 적어서 요청하면 됩니다.

## 6. 갤러리

- 페이지: `/gallery/`
- 고칠 파일: [`gallery/data.js`](gallery/data.js) (행사 목록), 사진은 `gallery/photos/연도/행사-id/`
- 자세한 구조 설명: [`gallery/README.md`](gallery/README.md)

![갤러리 페이지](docs/images/gallery.jpg)

행사 하나마다 큰 사진(긴 변 2000px 이하 WebP)과 목록용 작은 사진(720×480px WebP)이 둘 다 필요해서 AI에게 맡기는 것을 권합니다.

**새 행사 추가 프롬프트**

```text
IPC Lab 홈페이지 저장소(kaistipc-alt/IPC_Lab_Homepage)의 갤러리에 새 행사를 추가해 줘.
- 행사 이름: [2027년 봄 MT]
- 연도: [2027]
- 설명(선택): [한 줄 설명]
- 사진: 첨부한 파일들. 순서는 [파일 이름 순서대로 / 직접 지정]. 첫 번째 사진이 대표 사진이야.

할 일 (gallery/README.md 의 "새 이벤트 추가" 규칙대로):
1. 행사 id 를 영문 소문자와 - 로 정해 줘 (예: 2027-spring-mt). 기존 id 와 겹치면 안 돼.
2. 사진을 긴 변 2000px 이하 WebP로 바꿔 gallery/photos/[연도]/[id]/01.webp, 02.webp … 로 저장하고,
   각 사진의 720×480px 썸네일(가운데 기준으로 잘라서)을 같은 폴더의 thumbs/ 에 같은 이름으로 저장해 줘.
3. gallery/data.js 의 window.GALLERY_ALBUMS 배열 맨 앞에 이 행사를 기존 항목과 같은 형식으로 추가해 줘.
4. 기존 행사와 사진은 건드리지 마.
작업 전에 저장소의 README.md를 읽고 그 규칙을 따라 줘.
끝나면 node tests/gallery.spec.cjs 를 실행해 보고(실행 환경이 안 되면 그렇다고 알려 줘), main 브랜치에 올려 줘.
```

함께 넘길 것: 행사 사진 원본들(얼굴이 나온 사람의 공개 동의 확인), 행사 이름, 연도.

**사진을 빼거나 행사 이름만 바꿀 때:** `gallery/data.js` 에서 해당 행사의 `"title"` 글자를 고치거나, `photos` 안에서 그 사진의 `{ "src": …, "thumb": … }` 묶음을 지웁니다 (앞뒤 쉼표에 주의).

## 7. 표지의 모집 안내 문구 (구글 사이트)

표지(Home)에 보이는 "We are recruiting graduate students for Fall 2027 … / 2027 가을학기 대학원생 • … 모집" 문구와 "CONTACT US →", "Explore Our Research →" 버튼은 **구글 사이트 안에** 있습니다. 이 저장소에는 없습니다.

1. https://sites.google.com 에 편집 권한이 있는 구글 계정으로 들어가 **IPC Lab @ KAIST** 사이트를 엽니다. (권한이 없으면 교수님이나 현재 관리자에게 "편집자로 공유"를 요청합니다.)
2. 오른쪽 "페이지" 탭에서 **Home** 을 고릅니다.
3. 모집 문구를 누릅니다.
   - 글상자면 그 자리에서 글자를 바로 고칩니다.
   - "삽입(Embed)" 블록이면 블록을 누르고 **연필 아이콘(수정)** 을 누르면 코드가 열립니다. 코드에서 학기·연도 같은 **글자 부분만** 찾아서 바꾸고 **다음 → 삽입** 을 누릅니다. 코드가 어렵다면 코드 전체를 복사해 AI에게 `이 HTML에서 모집 문구를 "[새 문구]"로만 바꿔 줘. 나머지는 한 글자도 바꾸지 마.` 라고 요청한 뒤 결과를 붙여 넣습니다.
4. 오른쪽 위 **게시(Publish)** 를 눌러야 실제 사이트에 반영됩니다. 게시 전에 "미리보기"로 PC와 휴대폰 화면을 확인하세요.

학기가 바뀔 때는 이 표지 문구와 [Contact 페이지](#8-contact-페이지와-모집-공지-구글-사이트)를 **함께** 바꿔야 합니다.

참고: 구글 사이트의 삽입 블록 안 버튼은 같은 탭에서 다른 페이지로 이동할 수 없고 새 탭으로만 열립니다. 같은 탭 이동이 필요하면 구글 사이트의 기본 "버튼" 기능을 쓰세요.

## 8. Contact 페이지와 모집 공지 (구글 사이트)

Contact 페이지(대학원생·학부 개별연구생·박사후연구원 모집 안내, 지원 방법, 주소)는 전부 구글 사이트의 글상자입니다.

1. [7장](#7-표지의-모집-안내-문구-구글-사이트)과 같은 방법으로 사이트 편집 화면을 열고 "페이지" 탭에서 **Contact** 를 고릅니다.
2. 고칠 문단을 눌러 글자를 바로 수정합니다. 영문과 국문이 나란히 있으니 **둘 다** 고칩니다 (예: "Graduate Students (2027 Fall)" 제목, 본문의 학기, 장학생 종류).
3. **게시(Publish)** 를 누릅니다.

메뉴 이름·순서, 맨 아래 주소(바닥글), 표지 배경 사진도 구글 사이트 편집 화면에서 바꿉니다.

## 9. Research Area 문구와 그림

Research Area 페이지(`research-area-v3/`)는 스크립트로 만들어지는 페이지라서 `index.html` 을 직접 고치면 다음 빌드 때 사라질 수 있습니다. 구조와 그림 만드는 법은 [`research-area-v3/HANDOVER.md`](research-area-v3/HANDOVER.md) 에 있습니다. AI에게 다음처럼 요청하세요.

```text
IPC Lab 홈페이지 저장소(kaistipc-alt/IPC_Lab_Homepage)의 Research Area 페이지를 수정해 줘.
- 바꿀 곳: [예: RF Systems 상세 페이지의 02번 주제 설명]
- 바꿀 내용: [새 문장 / 첨부한 그림으로 교체]
먼저 README.md 와 research-area-v3/HANDOVER.md 를 읽고, 빌드 스크립트(tools/research-area/)가 만드는 파일이면
스크립트 쪽을 고친 뒤 다시 빌드해 줘. 요청한 부분 외에는 바꾸지 마.
1440 / 768 / 390px 폭에서 깨지는 곳이 없는지 확인하고 main 브랜치에 올려 줘.
```

함께 넘길 것: 바꿀 위치(페이지와 항목), 새 문장(영문), 그림을 바꾼다면 원본 그림 파일. 과제 목록만 바꾸는 것은 [2장](#2-research-area의-현재-과제-current-projects)으로 충분합니다.

## 10. 문제가 생겼을 때

**고쳤는데 홈페이지가 그대로예요**
1. 1~2분 기다린 뒤 Ctrl+F5로 새로고침합니다.
2. 저장소 **Actions** 탭을 봅니다. 노란 점이면 아직 반영 중, 빨간 ✗ 이면 형식 오류입니다.
3. 구글 사이트 쪽 문구라면 **게시**를 눌렀는지 확인합니다.

**Actions가 빨간 ✗ 예요** — 눌러 보면 오류가 난 파일과 줄 번호가 나옵니다. 대부분 다음 중 하나입니다.
- 띄어쓰기 칸 수가 위아래 줄과 다름
- 큰따옴표가 하나 빠졌거나, 글 안의 큰따옴표를 `\"` 로 쓰지 않음
- 탭 키로 들여쓰기 함

오류 메시지에 `503` 이나 `No server is currently available` 이 보이면 파일 문제가 아니라 GitHub 쪽 일시 장애입니다. 그 실행 화면 오른쪽 위 **Re-run jobs → Re-run failed jobs** 를 누르면 됩니다.

고치기 어려우면 오류 메시지와 파일 내용을 AI에게 붙여 넣고 "형식 오류만 고쳐 줘"라고 하면 됩니다.

**되돌리고 싶어요** — 파일 화면 오른쪽 위 **History** 에서 바꾸기 전 버전을 열어 내용을 복사해 다시 붙여 넣거나, 해당 변경(commit) 화면의 `…` 메뉴에서 **Revert** 를 누릅니다.

## 11. 구글 사이트와 저장소의 연결 (주소 목록)

구글 사이트의 각 페이지에는 "삽입 → URL" 로 아래 주소가 들어갑니다. 내용만 고칠 때는 건드릴 필요가 없고, 저장소 이름이나 계정이 바뀔 때만 바꿉니다 (블록을 누르고 연필 아이콘 → 주소 교체 → 게시).

| 구글 사이트 페이지 | 넣는 주소 |
| --- | --- |
| Home (뉴스 블록) | https://kaistipc-alt.github.io/IPC_Lab_Homepage/news/ |
| Members | https://kaistipc-alt.github.io/IPC_Lab_Homepage/members/principal-investigator/ |
| Members → Principal Investigator | https://kaistipc-alt.github.io/IPC_Lab_Homepage/members/principal-investigator/ |
| Members → Researchers | https://kaistipc-alt.github.io/IPC_Lab_Homepage/members/ |
| Research Area | https://kaistipc-alt.github.io/IPC_Lab_Homepage/research-area-v3/ |
| Publication | https://kaistipc-alt.github.io/IPC_Lab_Homepage/publications/ |
| Gallery | https://kaistipc-alt.github.io/IPC_Lab_Homepage/gallery/ |

GitHub Pages 설정: 저장소 Settings → Pages → Source "Deploy from a branch", Branch `main` / `(root)`.

## 12. 관리 권한과 인수인계

- **GitHub:** 연구실 공용 계정 `kaistipc-alt` 가 저장소 주인입니다. 새 관리자는 저장소 Settings → Collaborators 에서 본인 GitHub 계정을 초대받으면 됩니다. 졸업한 관리자는 같은 화면에서 제거합니다.
- **구글 사이트:** 사이트 편집 화면 오른쪽 위 사람 모양 아이콘(공유)에서 새 관리자를 "편집자"로 추가합니다.
- **AI(Claude Code)로 올리려면:** `kaistipc-alt` 계정에 Claude GitHub 앱이 이 저장소에 설치되어 있어야 하고(설치됨), 작업하는 사람의 GitHub 계정이 Collaborator 여야 합니다.

## 13. 폴더 구조

```
_data/            뉴스·과제·논문 내용 (여기만 고치면 됨)
data/             _data 파일을 홈페이지용 JSON으로 바꾸는 틀 (고치지 않음)
news/             News 페이지 (사진은 news/images/)
publications/     Publications 페이지 (그림은 publications/images/)
research-area-v3/ Research Area 페이지 (현재 사용 중)
research area/    예전 Research Area (보관용)
members/          구성원 페이지
images/           구성원 사진
gallery/          갤러리 페이지와 사진
docs/images/      이 안내서의 그림
tools/            페이지를 다시 만드는 스크립트, 예전 구글 시트·Apps Script 코드(보관용)
tests/            자동 점검 스크립트
```

## 14. 이 안내서의 검증 기록

2026-12-23에 아래 방법을 실제로 시험해 화면에 반영되는 것을 확인했습니다 (GitHub Pages와 같은 방식으로 빌드한 사본에서 시험).

| 항목 | 시험한 내용 | 결과 |
| --- | --- | --- |
| 뉴스 | 강조·요약·행사·사진이 있는 2027-01 뉴스 추가, 제목 안 큰따옴표 | 강조 카드 맨 앞과 2027 연도 버튼에 표시됨 |
| 과제 | `app: "ev"` 진행 과제, `area` 만 있는 완료 과제 추가 | 메인과 EV 페이지에 표시, 완료 과제는 접기 안에 표시됨 |
| 논문 | 수상 표시와 그림이 있는 2027 저널 논문 추가 | J30 번호 자동 부여, 2027 버튼 생성, 구성원 이름 굵게 표시됨 |
| 멤버 | 마지막 카드 복사로 추가, 연구 분야 글자 수정 | 목록 끝에 표시됨 |
| 갤러리 | 2027 행사와 사진·썸네일 추가 | 2027 연도와 행사가 표시됨 |

구글 사이트 쪽(7, 8장)은 공용 사이트를 실제로 바꾸게 되므로 시험하지 않았고, 현재 사이트 구성을 확인해 절차만 적었습니다.
