import docx
import sys

try:
    doc = docx.Document('Sample Penetration Test Report - Lab Environment (2).docx')
except Exception as e:
    print(f'Error opening file: {e}')
    sys.exit(1)

print('--- Paragraphs ---')
for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    if text:
        dt = (text[:120] + '...') if len(text) > 120 else text
        print(f'{i} [{p.style.name}]: {dt}')

print('\n--- Tables ---')
for i, table in enumerate(doc.tables):
    print(f'Table {i}:')
    for row in table.rows:
        try:
            row_data = [cell.text.strip().replace("\n", " ") for cell in row.cells]
            print(f'  {row_data}')
        except:
            pass

print('\n--- Identification ---')
for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    if 'F-01' in text: print(f'F-01 Match at {i}: {text[:100]}')
    if 'F-02' in text: print(f'F-02 Match at {i}: {text[:100]}')
    if 'Summary' in text and 'Finding' in text: print(f'Summary Heading Match at {i}: {text[:100]}')
