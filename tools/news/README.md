> **지금도 사용 중입니다.** 홈페이지의 News 페이지가 구글 시트의 공개 내용을 이 Apps Script("IPC Lab News" 웹앱)에서 30초마다 읽습니다. 웹앱 배포를 끄거나 주소를 바꾸면 이 갱신이 멈추고, `tools/sheet-sync/` 가 저장소에 저장해 둔 내용만 나옵니다. 사용법은 루트의 README.md를 보세요. 아래는 스크립트를 처음 설치할 때의 기록입니다.

# Fast News page

`news/index.html` is the News block for the Google Site (Insert → Embed → By URL:
https://kaistipc-alt.github.io/IPC_Lab_Homepage/news/). It shows news at once and refreshes from the sheet.

- Data: Google Sheet "IPC Lab 뉴스 관리", tab 뉴스관리 (unchanged). Apps Script "IPC Lab News" serves it as JSON at `?type=news` (`News-feed.gs`).
- Load order: the list this browser saw last time (localStorage), else the copy built into the page; then the live list from `?type=news` (about 2 s) replaces it unless the reader has already clicked.
- Rebuild the built-in copy (optional, for first-time visitors): `python -I tools/news/build-news.py .` then commit.
- Look and behaviour: `style.css`, `markup.html`, `news.js` (copied from the Apps Script News page, 2026-11-03).
