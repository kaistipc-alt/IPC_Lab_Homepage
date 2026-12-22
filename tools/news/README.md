> **보관용 (2026-12-22부터 사용하지 않음).** 뉴스·과제·논문은 구글 시트에서 고치고, Apps Script 대신 `tools/sheet-sync/` 가 1시간마다 저장소로 가져옵니다. 루트의 README.md를 보세요. 아래는 예전 Apps Script 방식의 기록입니다.

# Fast News page

`news/index.html` is the News block for the Google Site (Insert → Embed → By URL:
https://kaistipc-alt.github.io/IPC_Lab_Homepage/news/). It shows news at once and refreshes from the sheet.

- Data: Google Sheet "IPC Lab 뉴스 관리", tab 뉴스관리 (unchanged). Apps Script "IPC Lab News" serves it as JSON at `?type=news` (`News-feed.gs`).
- Load order: the list this browser saw last time (localStorage), else the copy built into the page; then the live list from `?type=news` (about 2 s) replaces it unless the reader has already clicked.
- Rebuild the built-in copy (optional, for first-time visitors): `python -I tools/news/build-news.py .` then commit.
- Look and behaviour: `style.css`, `markup.html`, `news.js` (copied from the Apps Script News page, 2026-11-03).
