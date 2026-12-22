"""Copy the public rows of the Google Sheet "IPC Lab 뉴스 관리" into this repository.

    SHEET_ID=... python tools/sheet-sync/sync.py            # what the GitHub Action runs
    python tools/sheet-sync/sync.py --file export.xlsx      # try it with a downloaded copy
    --force                                                 # accept a large drop in the number of rows

Tabs 뉴스관리 / Publications / Projects -> _data/news.yml, publications.yml, projects.yml.
Pictures in the image cells -> news/images/, publications/images/, research-area-v3/assets/partners/.

This repository is public and the sheet is not meant to be. Drafts, hidden rows and internal notes
must never be written to a file or printed: messages name only the tab and the row number, and the
sheet ID comes from the SHEET_ID secret.
"""
import argparse
import datetime
import hashlib
import io
import json
import os
import posixpath
import re
import sys
import urllib.error
import urllib.request
import warnings
import zipfile
from pathlib import Path
from xml.etree import ElementTree

import openpyxl

ROOT = Path(__file__).resolve().parents[2]
MAX_IMAGE = 5 * 1024 * 1024
CATEGORY = {'수상': 'Award', '저널': 'Journal', '학회': 'Conference', '구성원': 'People', '연구': 'Research',
            '산학협력': 'Collaboration', '교수소식': 'Recognition', '학술활동': 'Service'}
APPS = ('ai', 'ev', 'humanoids', 'rf', 'wpt')
SKIP_WORDS = {'a', 'an', 'the', 'of', 'for', 'and', 'with', 'in', 'on', 'to', 'by', 'using'}
NOTICE = ('# 이 파일은 구글 시트 "IPC Lab 뉴스 관리"의 {tab} 탭에서 자동으로 만들어집니다. 직접 고치지 마세요.\n'
          '# 여기서 고친 내용은 다음 자동 반영 때 시트 내용으로 덮어써집니다. 사용법: README.md\n')
problems = []


def warn(tab, row, message):
    problems.append(f'{tab} 탭 {row}행: {message}')


# ---------- reading the sheet ----------

def download(sheet_id):
    url = f'https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=xlsx'
    status, data = 200, b''
    try:
        with urllib.request.urlopen(url, timeout=90) as response:
            data = response.read()
    except urllib.error.HTTPError as error:
        status = error.code
    if not data.startswith(b'PK'):
        sys.exit(f'시트를 읽지 못했습니다 ({status}). 시트 공유가 "링크가 있는 모든 사용자 - 뷰어"인지 확인하세요.')
    return data


def cell_images(archive, sheet_name):
    """{(row, column): bytes} for the pictures of one tab; row and column start at 1."""
    rel = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
    main = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
    draw = '{http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing}'
    blip = '{http://schemas.openxmlformats.org/drawingml/2006/main}blip'

    def targets(part):
        name = posixpath.join(posixpath.dirname(part), '_rels', posixpath.basename(part) + '.rels')
        if name not in archive.namelist():
            return {}
        return {r.get('Id'): (r.get('Type').rsplit('/', 1)[-1],
                              posixpath.normpath(posixpath.join(posixpath.dirname(part), r.get('Target'))).lstrip('/'))
                for r in ElementTree.fromstring(archive.read(name)) if r.get('TargetMode') != 'External'}

    book = 'xl/workbook.xml'
    sheet = next(s for s in ElementTree.fromstring(archive.read(book)).iter(main + 'sheet') if s.get('name') == sheet_name)
    found = {}
    for kind, drawing in targets(targets(book)[sheet.get(rel + 'id')][1]).values():
        if kind != 'drawing':
            continue
        media = targets(drawing)
        for anchor in ElementTree.fromstring(archive.read(drawing)):
            start, picture = anchor.find(draw + 'from'), next(anchor.iter(blip), None)
            if start is None or picture is None or picture.get(rel + 'embed') not in media:
                continue
            at = int(start.find(draw + 'row').text) + 1, int(start.find(draw + 'col').text) + 1
            found.setdefault(at, archive.read(media[picture.get(rel + 'embed')][1]))
    return found


def read_tab(book, archive, name, headers, image_column):
    """Yield (row number, {header: value}, picture bytes or None) for every row that is not empty."""
    if name not in book.sheetnames:
        sys.exit(f'"{name}" 탭이 없습니다. 탭 이름을 바꿨다면 원래대로 돌려 주세요.')
    sheet = book[name]
    head = [str(c.value or '').strip() for c in sheet[1]]
    missing = [h for h in headers if h not in head]
    if missing:
        sys.exit(f'{name} 탭의 첫 행에 {", ".join(missing)} 열이 없습니다. 열 제목을 원래대로 돌려 주세요.')
    images = cell_images(archive, name)
    for number, values in enumerate(sheet.iter_rows(min_row=2, values_only=True), 2):
        row = {h: values[head.index(h)] for h in headers}
        if any(v not in (None, '') for v in values):
            yield number, row, images.get((number, head.index(image_column) + 1))


def text(value, lines=False):
    if value is None:
        return ''
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    value = re.sub(r'[^\S\n]+', ' ', str(value).replace('\r\n', '\n'))
    value = re.sub(r' ?\n ?', '\n', value) if lines else value.replace('\n', ' ')
    return value.strip()


def year_month(value):
    """(year, month) from 2026-12, 2026.1 or a date cell; None when it is something else."""
    if isinstance(value, datetime.datetime):
        return value.year, value.month
    match = re.fullmatch(r'((?:19|20)\d{2})[-./](\d{1,2})', text(value))
    return (int(match[1]), int(match[2])) if match and 1 <= int(match[2]) <= 12 else None


# ---------- pictures ----------

def image_type(data):
    for magic, extension in ((b'\x89PNG\r\n\x1a\n', 'png'), (b'\xff\xd8\xff', 'jpg'), (b'GIF8', 'gif')):
        if data.startswith(magic):
            return extension
    return 'webp' if data[:4] == b'RIFF' and data[8:12] == b'WEBP' else None


def slug(value, words=5):
    parts = [w for w in re.sub(r'[^a-z0-9]+', ' ', value.lower()).split() if w not in SKIP_WORDS]
    return '-'.join(parts[:words]) or 'image'


class Pictures:
    def __init__(self):
        self.files = {}

    def add(self, tab, row, data, folder, name, address=''):
        """Queue a picture and return its path in the repository, or '' when it cannot be used."""
        if data is None and address.startswith('https://'):
            try:
                with urllib.request.urlopen(urllib.request.Request(address, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30) as r:
                    data = r.read(MAX_IMAGE + 1)
            except (OSError, ValueError):
                warn(tab, row, '이미지 주소를 열 수 없어 그림 없이 반영했습니다.')
                return ''
        if data is None:
            return ''
        extension = image_type(data)
        if not extension or len(data) > MAX_IMAGE:
            warn(tab, row, '그림은 5MB 이하의 PNG, JPG, GIF, WebP만 쓸 수 있어 그림 없이 반영했습니다.')
            return ''
        path, n = f'{folder}/{name}.{extension}', 2
        while self.files.get(path, data) != data:
            path, n = f'{folder}/{name}-{n}.{extension}', n + 1
        self.files[path] = data
        return path


# ---------- the three tabs ----------

def news(book, archive, pictures):
    tab, items = '뉴스관리', []
    headers = ['공개상태', '뉴스월', '분류', '제목', '본문', '상단강조', '카드요약', '카드주제', '카드제목', '행사명', '행사안내', '이미지', '이미지설명']
    for row, r, picture in read_tab(book, archive, tab, headers, '이미지'):
        if text(r['공개상태']) != '공개':
            continue
        date, category, title, body = year_month(r['뉴스월']), text(r['분류']), text(r['제목']), text(r['본문'], lines=True)
        if not (date and category and title and body):
            warn(tab, row, '뉴스월(예: 2026-12), 분류, 제목, 본문 중 빠지거나 형식이 틀린 칸이 있어 반영하지 않았습니다.')
            continue
        date = '%d-%02d' % date
        item = {'date': date, 'category': CATEGORY.get(category, category), 'title': title, 'text': body}
        if text(r['상단강조']).lower() == 'true':
            item['highlight'] = True
            item.update({k: text(r[h]) for k, h in (('summary', '카드요약'), ('topic', '카드주제'), ('headline', '카드제목'),
                                                    ('event', '행사명'), ('event_details', '행사안내')) if text(r[h])})
        image = pictures.add(tab, row, picture, 'news/images', f'{date}-{slug(title)}', text(r['이미지']))
        if image:
            item.update(image=image, image_alt=text(r['이미지설명']) or title)
        items.append(item)
    return items


def publications(book, archive, pictures):
    tab, lists = 'Publications', {'journals': [], 'conferences': []}
    headers = ['공개상태', '구분', '연도', '제목', '저자', '게재지·특허정보', '논문링크', '특별표기', '그림', '정렬']
    for row, r, picture in read_tab(book, archive, tab, headers, '그림'):
        kind = {'저널': 'journals', '학회': 'conferences'}.get(text(r['구분']))
        if text(r['공개상태']) != '공개' or not kind:
            continue
        year, title, order = text(r['연도']), text(r['제목']), text(r['정렬'])
        if not re.fullmatch(r'(19|20)\d{2}', year) or not title:
            warn(tab, row, '연도(4자리)나 제목이 없어 반영하지 않았습니다.')
            continue
        month = int(order[4:]) if re.fullmatch(year + r'(0[1-9]|1[0-2])', order) else 0
        if order not in ('', '0') and not month:
            warn(tab, row, '정렬 값이 연도와 맞지 않아(예: 202610) 월 미상으로 반영했습니다.')
        item = {'title': title, 'authors': text(r['저자']), 'venue': text(r['게재지·특허정보']), 'year': int(year), 'month': month}
        if re.fullmatch(r'https?://[^\s<>"\\]+', text(r['논문링크'])):
            item['link'] = text(r['논문링크'])
        badges = [b.strip() for b in text(r['특별표기']).split('|') if b.strip()]
        if badges:
            item['badges'] = badges
        image = pictures.add(tab, row, picture, 'publications/images', f'{year}-{slug(title)}', text(r['그림']))
        if image:
            item['image'] = image
        lists[kind].append(item)
    return lists


def projects(book, archive, pictures):
    tab, folder, items = 'Projects', 'research-area-v3/assets/partners', []
    headers = ['status', 'app', 'area', 'title', 'partner', 'partner_short', 'logo', 'start', 'end', 'order', 'visible']
    for row, r, picture in read_tab(book, archive, tab, headers, 'logo'):
        # Hidden unless the row says Y: a row that is still being written must not become public.
        if text(r['visible']).upper() != 'Y' or not text(r['title']):
            if text(r['title']) and not text(r['visible']):
                warn(tab, row, 'visible 칸이 비어 있어 반영하지 않았습니다. 공개하려면 Y로 바꿔 주세요.')
            continue
        logo, app, short = text(r['logo']), text(r['app']).lower(), text(r['partner_short'])
        if picture:
            name = f'{slug(short or text(r["partner"]), 3)}-{hashlib.sha256(picture).hexdigest()[:8]}'
            logo = posixpath.basename(pictures.add(tab, row, picture, folder, name))
        elif logo and not logo.startswith('https://') and not (re.fullmatch(r'[\w.-]+', logo) and (ROOT / folder / logo).is_file()):
            warn(tab, row, '로고 파일이 저장소에 없어 기관 이름으로 표시했습니다. logo 칸에 그림을 직접 넣어 주세요.')
            logo = ''
        if app and app not in APPS:
            warn(tab, row, f'app 칸은 {", ".join(APPS)} 중 하나여야 해서 비운 것으로 처리했습니다.')
            app = ''
        item = {'title': text(r['title']), 'partner': text(r['partner']), 'partner_short': short, 'logo': logo, 'app': app}
        if text(r['area']):
            item['area'] = text(r['area'])
        for key in ('start', 'end'):
            # A number cell turns 2025.10 into 2025.1; January is written 2025.01.
            value = text(r[key])
            value = value + '0' if re.fullmatch(r'\d{4}\.1', value) else value
            when = year_month(r[key]) if isinstance(r[key], datetime.datetime) else year_month(value)
            item[key] = '%d.%02d' % when if when else value if re.fullmatch(r'\d{4}', value) else ''
            if value and not item[key]:
                warn(tab, row, f'{key} 칸은 2025.10 형식이어야 해서 비운 것으로 처리했습니다.')
        item['status'] = 'completed' if text(r['status']).lower() == 'completed' else 'ongoing'
        order = text(r['order'])
        items.append((float(order) if re.fullmatch(r'\d+(\.\d+)?', order) and float(order) else 999, item))
    return [item for _, item in sorted(items, key=lambda pair: pair[0])]


# ---------- writing ----------

PLAIN = {'category', 'status'}


def yaml_items(items, indent=''):
    """JSON strings are valid YAML double-quoted strings, so no YAML library is needed."""
    blocks = []
    for item in items:
        lines = [f'{key}: {value if key in PLAIN and re.fullmatch("[A-Za-z]+", value) else json.dumps(value, ensure_ascii=False)}'
                 for key, value in item.items()]
        blocks.append(f'{indent}- ' + f'\n{indent}  '.join(lines) + '\n')
    return '\n'.join(blocks)


def main():
    options = argparse.ArgumentParser()
    options.add_argument('--file')
    options.add_argument('--force', action='store_true')
    options = options.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    if not options.file and not os.environ.get('SHEET_ID'):
        sys.exit('SHEET_ID 가 없습니다. 저장소 Settings → Secrets and variables → Actions 를 확인하세요.')
    data = Path(options.file).read_bytes() if options.file else download(os.environ['SHEET_ID'])
    warnings.simplefilter('ignore')
    book, archive, pictures = openpyxl.load_workbook(io.BytesIO(data), data_only=True), zipfile.ZipFile(io.BytesIO(data)), Pictures()

    n, p, j = news(book, archive, pictures), publications(book, archive, pictures), projects(book, archive, pictures)
    files = {
        '_data/news.yml': NOTICE.format(tab='뉴스관리') + '\n' + yaml_items(n),
        '_data/publications.yml': NOTICE.format(tab='Publications') + '\njournals:\n\n' + yaml_items(p['journals'], '  ')
                                  + '\nconferences:\n\n' + yaml_items(p['conferences'], '  '),
        '_data/projects.yml': NOTICE.format(tab='Projects') + '\n' + yaml_items(j),
    }
    counts = {'_data/news.yml': ('뉴스', len(n)), '_data/publications.yml': ('논문', len(p['journals']) + len(p['conferences'])),
              '_data/projects.yml': ('과제', len(j))}

    # Stop before writing anything if the sheet looks damaged (for example rows deleted by accident).
    before = {path: (ROOT / path).read_text(encoding='utf-8') if (ROOT / path).exists() else '' for path in files}
    summary = []
    for path, (label, count) in counts.items():
        old = len(re.findall(r'^ *(?:- )?title:', before[path], re.M))
        if not options.force and (count == 0 or count < old * 0.7):
            sys.exit(f'{label}이(가) {old}개에서 {count}개로 크게 줄어 반영하지 않았습니다. 의도한 변경이면 Run workflow 에서 force 를 켜고 실행하세요.')
        summary.append(f'{label} {count}개' + (f'({count - old:+d})' if count != old else ''))

    for path, content in files.items():
        (ROOT / path).write_text(content, encoding='utf-8', newline='\n')
    for path, content in pictures.files.items():
        target = ROOT / path
        if not target.exists() or target.read_bytes() != content:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
    # Remove pictures that the previous version of the lists used and the new one does not.
    used = lambda contents: set(re.findall(r'^ *image: "((?:news|publications)/images/[\w.-]+)"', '\n'.join(contents), re.M))
    for path in used(before.values()) - used(files.values()):
        (ROOT / path).unlink(missing_ok=True)

    report = ['시트 반영: ' + ', '.join(summary)] + ['- ' + x for x in problems]
    print('\n'.join(report))
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        Path(os.environ['GITHUB_STEP_SUMMARY']).write_text('\n'.join(report) + '\n', encoding='utf-8')
    if os.environ.get('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as output:
            output.write('message=' + ', '.join(summary) + '\n')


if __name__ == '__main__':
    main()
