from docx import Document
from docx.shared import Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

in_path = r"c:\study material\pts\pts-repo\Penetration Test Report - Lab Environment - 10 Findings.docx"
out_path = r"c:\study material\pts\pts-repo\Penetration Test Report - Lab Environment - 10 Findings - styled.docx"

doc = Document(in_path)

style_map = {
    'Heading 1': 18,
    'Heading 2': 16,
    # Make F-0X headings (Heading 3)
    'Heading 3': 14,
    'Heading 4': 12,
}


def set_paragraph_top_border(paragraph, color='000000', sz='24', space='1', val='single'):
    p = paragraph._p
    pPr = p.get_or_add_pPr()
    pBdr = pPr.find(qn('w:pBdr'))
    if pBdr is None:
        pBdr = OxmlElement('w:pBdr')
        pPr.append(pBdr)
    top = OxmlElement('w:top')
    top.set(qn('w:val'), val)
    top.set(qn('w:sz'), str(sz))
    top.set(qn('w:space'), str(space))
    top.set(qn('w:color'), color)
    pBdr.append(top)

for style_name, size in style_map.items():
    try:
        style = doc.styles[style_name]
        font = style.font
        font.size = Pt(size)
        font.bold = True
    except Exception as e:
        print(f"Could not update style {style_name}: {e}")

for p in doc.paragraphs:
    if p.style and p.style.name in style_map:
        try:
            for run in p.runs:
                run.font.size = Pt(style_map[p.style.name])
                run.font.bold = True
        except Exception:
            pass

# Bold known subheading labels and add a divider for each finding heading
subheading_labels = [
    'Title', 'Target', 'Description', 'Steps to Reproduce',
    'Evidence', 'CVSS 3.1 Score', 'Remediation', 'References'
]

for p in doc.paragraphs:
    text = p.text.strip()
    lower_text = text.lower()
    if text.startswith('F-') and (p.style and 'Heading' in p.style.name):
        try:
            for run in p.runs:
                run.font.size = Pt(style_map.get(p.style.name, 12))
                run.font.bold = True
            set_paragraph_top_border(p, color='000000', sz='24')
        except Exception:
            pass

    try:
        if any(lower_text == s.lower() or lower_text.startswith(s.lower() + ':') or lower_text.startswith(s.lower() + ' ') for s in subheading_labels):
            for run in p.runs:
                run.font.bold = True
    except Exception:
        pass

# Save to a new file to avoid locking issues
try:
    doc.save(out_path)
    print('Saved styled document:', out_path)
except Exception as e:
    print('Failed to save styled document:', e)
