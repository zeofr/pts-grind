import docx
from docx.document import Document
from docx.oxml.table import CT_Tbl
from docx.oxml.text.paragraph import CT_P
from docx.table import Table
from docx.text.paragraph import Paragraph

def iter_block_items(parent):
    parent_elm = parent.element.body
    for child in parent_elm.iterchildren():
        if isinstance(child, CT_P):
            yield Paragraph(child, parent)
        elif isinstance(child, CT_Tbl):
            yield Table(child, parent)

path = r'c:\study material\pts\pts-repo\Sample Penetration Test Report - Lab Environment (2).docx'
doc = docx.Document(path)

p_count = 0
for item in iter_block_items(doc):
    if isinstance(item, Paragraph):
        if 52 <= p_count <= 147:
            print(f"P{p_count} [{item.style.name}]: {item.text}")
        p_count += 1
    elif isinstance(item, Table):
        # We define 'inside the range' as occurring after P52 has been seen
        # and before P148 has been seen.
        if 52 <= p_count <= 147:
            print(f"\n[Table following P{p_count-1}]")
            for row in item.rows:
                row_text = []
                for cell in row.cells:
                    # Collect all paragraph text in cell
                    cell_content = ' '.join(p.text.strip() for p in cell.paragraphs)
                    row_text.append(cell_content)
                print(" | ".join(row_text))
            print("")
