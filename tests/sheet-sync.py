"""python tests/sheet-sync.py   (needs openpyxl, Pillow and PyYAML)

Builds a small sheet with public, draft and hidden rows and checks what sync.py writes.
"""
import io
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import openpyxl
import yaml
from openpyxl.drawing.image import Image as CellImage
from PIL import Image

SCRIPT = Path(__file__).resolve().parents[1] / 'tools/sheet-sync/sync.py'
SECRET = 'DO-NOT-PUBLISH'


def picture(color):
    data = io.BytesIO()
    Image.new('RGB', (8, 6), color).save(data, 'PNG')
    return data.getvalue()


def workbook(news, papers, projects, images=()):
    book = openpyxl.Workbook()
    for name, head, rows in (
            ('뉴스관리', '공개상태 뉴스월 분류 제목 본문 상단강조 카드요약 카드주제 카드제목 행사명 행사안내 내부메모 이미지 이미지설명', news),
            ('Projects', 'status app area title partner partner_short logo start end order visible note', projects),
            ('Publications', '공개상태 구분 연도 제목 저자 게재지·특허정보 논문링크 특별표기 그림 정렬 내부메모 출처ID', papers)):
        sheet = book.create_sheet(name)
        sheet.append(head.split())
        for row in rows:
            sheet.append([row.get(h) for h in head.split()])
    for name, cell, data in images:
        book[name].add_image(CellImage(io.BytesIO(data)), cell)
    return book


def run(root, book, *options):
    book.save(root / 'sheet.xlsx')
    return subprocess.run([sys.executable, str(root / 'tools/sheet-sync/sync.py'), '--file', str(root / 'sheet.xlsx'), *options],
                          capture_output=True, text=True, encoding='utf-8')


def load(root, name):
    return yaml.safe_load((root / f'_data/{name}.yml').read_text(encoding='utf-8'))


NEWS = [{'공개상태': '공개', '뉴스월': '2027-1', '분류': '수상', '제목': 'A "quoted"  title: #1', '본문': 'One\nTwo', '상단강조': True, '카드주제': 'TOPIC', '내부메모': SECRET},
        {'공개상태': '작성 중', '뉴스월': '2027-01', '분류': '수상', '제목': SECRET, '본문': SECRET},
        {'공개상태': '공개', '뉴스월': 'soon', '분류': '수상', '제목': SECRET, '본문': SECRET}]
PAPERS = [{'공개상태': '공개', '구분': '저널', '연도': '2027', '제목': 'A Paper on Power', '저자': 'J. Baek', '게재지·특허정보': 'TPEL',
           '논문링크': 'https://doi.org/1', '특별표기': 'Award | Highlight', '정렬': 202703, '내부메모': SECRET},
          {'공개상태': '공개', '구분': '학회', '연도': 2026, '제목': 'Talk', '저자': 'J. Baek', '게재지·특허정보': 'APEC', '논문링크': 'javascript:1', '정렬': 0},
          {'공개상태': '작성 중', '구분': '저널', '연도': '2027', '제목': SECRET}, {'공개상태': '공개', '구분': '특허', '연도': '2027', '제목': SECRET}]
PROJECTS = [{'status': 'ongoing', 'app': 'ev', 'title': 'Second', 'partner': 'P', 'partner_short': 'P', 'logo': 'missing.png', 'start': 2025.1, 'order': '2', 'visible': 'Y', 'note': SECRET},
            {'status': 'completed', 'title': 'First', 'partner': 'Q', 'partner_short': 'Q Lab', 'start': '2024.03', 'end': '2025.02', 'order': '1', 'visible': 'Y'},
            {'status': 'ongoing', 'title': SECRET, 'visible': 'N'}, {'status': 'ongoing', 'title': SECRET}]

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    (root / 'tools/sheet-sync').mkdir(parents=True)
    (root / '_data').mkdir()
    shutil.copy(SCRIPT, root / 'tools/sheet-sync')
    red, blue, hidden = picture('red'), picture('blue'), picture('black')
    images = [('뉴스관리', 'M2', red), ('뉴스관리', 'M3', hidden), ('Publications', 'I2', blue), ('Publications', 'I4', hidden),
              ('Projects', 'G3', red), ('Projects', 'G4', hidden), ('Publications', 'A2', hidden)]
    result = run(root, workbook(NEWS, PAPERS, PROJECTS, images))
    assert result.returncode == 0, result.stderr

    # Drafts, hidden rows, notes and their pictures appear nowhere.
    written = [p for p in root.rglob('*') if p.is_file() and p.name not in ('sheet.xlsx', 'sync.py')]
    assert SECRET not in result.stdout + result.stderr
    assert all(SECRET.encode() not in p.read_bytes() and p.read_bytes() != hidden for p in written)
    assert len(written) == 6, written

    item, = load(root, 'news')
    assert item == {'date': '2027-01', 'category': 'Award', 'title': 'A "quoted" title: #1', 'text': 'One\nTwo', 'highlight': True, 'topic': 'TOPIC',
                    'image': 'news/images/2027-01-quoted-title-1.png', 'image_alt': 'A "quoted" title: #1'}, item
    assert (root / item['image']).read_bytes() == red
    papers = load(root, 'publications')
    assert papers['journals'] == [{'title': 'A Paper on Power', 'authors': 'J. Baek', 'venue': 'TPEL', 'year': 2027, 'month': 3, 'link': 'https://doi.org/1',
                                   'badges': ['Award', 'Highlight'], 'image': 'publications/images/2027-paper-power.png'}]
    assert papers['conferences'] == [{'title': 'Talk', 'authors': 'J. Baek', 'venue': 'APEC', 'year': 2026, 'month': 0}]
    first, second = load(root, 'projects')
    assert (first['title'], first['status'], first['start'], first['end'], first['app']) == ('First', 'completed', '2024.03', '2025.02', '')
    assert (root / 'research-area-v3/assets/partners' / first['logo']).read_bytes() == red and first['logo'].startswith('q-lab-')
    assert (second['title'], second['logo'], second['start'], second['end']) == ('Second', '', '2025.10', '')
    assert '뉴스관리 탭 4행' in result.stdout and 'Projects 탭 2행' in result.stdout and 'Projects 탭 5행' in result.stdout

    # The same sheet changes nothing; a replaced picture is updated; an unused one is removed.
    state = lambda: {p: p.read_bytes() for p in root.rglob('*') if p.is_file() and p.name != 'sheet.xlsx'}
    saved = state()
    run(root, workbook(NEWS, PAPERS, PROJECTS, images))
    assert state() == saved
    run(root, workbook(NEWS, PAPERS, PROJECTS, [('Publications', 'I2', red)]))
    assert (root / 'publications/images/2027-paper-power.png').read_bytes() == red and not (root / 'news/images/2027-01-quoted-title-1.png').exists()

    # A sheet that lost its rows or a column is refused and nothing is written.
    saved = state()
    empty = run(root, workbook([], PAPERS, PROJECTS))
    renamed = workbook(NEWS, PAPERS, PROJECTS)
    renamed['Publications']['A1'] = '상태'
    assert empty.returncode and run(root, renamed).returncode and state() == saved
    assert run(root, workbook([], PAPERS, PROJECTS), '--force').returncode == 0
print('sheet-sync: ok')
