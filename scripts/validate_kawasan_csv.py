#!/usr/bin/env python3
import csv
from pathlib import Path

SRC = Path('data/sumber_data_baru.csv')
REQUIRED_FIELDS = [
    'KECAMATAN',
    'DESA',
    'KAMPUNG',
    'RT/RW',
    'LUAS (Ha)',
    'KEWENANGAN',
    'Bobot Kumuh',
    'Tingkat Kekumuhan Awal',
    'Pembagian Kawasan Kumuh',
]
KEY_FIELDS = ['KECAMATAN', 'DESA', 'KAMPUNG', 'RT/RW']
EXPECTED_UNIQUE_ROWS = 602


def normalize_header(value):
    return ' '.join(str(value or '').strip().upper().split())


with SRC.open(newline='', encoding='utf-8-sig') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

headers = reader.fieldnames or []
header_lookup = {normalize_header(header): header for header in headers}
missing = [field for field in REQUIRED_FIELDS if normalize_header(field) not in header_lookup]

if missing:
    raise SystemExit(f'ERROR: kolom wajib tidak ditemukan: {missing!r}; header ditemukan={headers!r}')

empty_required = []
for field in REQUIRED_FIELDS:
    actual = header_lookup[normalize_header(field)]
    empty_count = sum(1 for row in rows if not (row.get(actual) or '').strip())
    if empty_count:
        empty_required.append((field, empty_count))

if empty_required:
    raise SystemExit(f'ERROR: ada kolom wajib yang kosong: {empty_required!r}')

seen, duplicates = set(), 0
for row in rows:
    key = tuple((row.get(header_lookup[normalize_header(field)]) or '').strip() for field in KEY_FIELDS)
    if key in seen:
        duplicates += 1
    else:
        seen.add(key)

print(f'source={SRC}')
print(f'source_rows={len(rows)}')
print(f'unique_rows={len(seen)}')
print(f'duplicates_found={duplicates}')
print(f'required_columns_ok={len(REQUIRED_FIELDS)}')
if len(seen) != EXPECTED_UNIQUE_ROWS:
    print(f'WARNING: unique_rows is not {EXPECTED_UNIQUE_ROWS}; please verify the source data completeness.')
