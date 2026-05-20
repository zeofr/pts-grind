from docx import Document
from docx.shared import Pt

sample_path = r"c:\study material\pts\pts-repo\Sample Penetration Test Report - Lab Environment (2).docx"
out_path = r"c:\study material\pts\pts-repo\Penetration Test Report - Lab Environment - 10 Findings.docx"

doc = Document(sample_path)
new = Document()

# Find where findings start (first paragraph that starts with "F-01")
start_idx = None
for i, p in enumerate(doc.paragraphs):
    if p.text.strip().startswith('F-01'):
        start_idx = i
        break
if start_idx is None:
    start_idx = 52  # fallback based on earlier inspection

# Copy leading paragraphs up to findings
for p in doc.paragraphs[:start_idx]:
    style_name = p.style.name if p.style is not None else None
    try:
        # Only apply the style if the new document has it
        available_style_names = [s.name for s in new.styles]
        if style_name and style_name in available_style_names:
            new.add_paragraph(p.text, style=style_name)
        else:
            new.add_paragraph(p.text)
    except Exception:
        new.add_paragraph(p.text)

# Copy first two tables (metadata and target inventory) if present
if len(doc.tables) >= 2:
    # Table 0
    t0 = doc.tables[0]
    new_t0 = new.add_table(rows=0, cols=len(t0.rows[0].cells))
    for r in t0.rows:
        row_cells = new_t0.add_row().cells
        for ci, c in enumerate(r.cells):
            row_cells[ci].text = c.text
    new.add_paragraph()
    # Table 1
    t1 = doc.tables[1]
    new_t1 = new.add_table(rows=0, cols=len(t1.rows[0].cells))
    for r in t1.rows:
        row_cells = new_t1.add_row().cells
        for ci, c in enumerate(r.cells):
            row_cells[ci].text = c.text
    new.add_paragraph()

# Recreate the finding template 10 times using the same headings and section labels
figure_counter = 1
for i in range(1, 11):
    fid = f"F-{i:02d}"
    # Heading
    new.add_paragraph(fid, style='Heading 3')
    # Title line
    new.add_paragraph(f"Title: Finding placeholder {i}")
    new.add_paragraph('')
    # Target
    new.add_paragraph(f"Target: http://TARGET_PLACEHOLDER_{i}")
    new.add_paragraph('')
    new.add_paragraph('')
    new.add_paragraph('')
    # Description
    new.add_paragraph('Description')
    new.add_paragraph('')
    new.add_paragraph(f"This is a placeholder description for finding {i}. Replace with actual details.")
    new.add_paragraph('')
    new.add_paragraph('')
    # Steps to Reproduce
    new.add_paragraph('Steps to Reproduce')
    new.add_paragraph('')
    new.add_paragraph('1. Step one (placeholder)')
    new.add_paragraph('2. Step two (placeholder)')
    new.add_paragraph('3. Step three (placeholder)')
    new.add_paragraph('')
    new.add_paragraph('')
    # Evidence and Figures
    new.add_paragraph('Evidence')
    new.add_paragraph('')
    for f in range(3):
        new.add_paragraph(f"Figure {figure_counter}: Placeholder screenshot or description")
        new.add_paragraph('')
        figure_counter += 1
    new.add_paragraph('')
    # CVSS 3.1 Score table
    new.add_paragraph('CVSS 3.1 Score')
    new.add_paragraph('')
    cvss = new.add_table(rows=4, cols=2)
    cvss.style = 'Table Grid'
    cvss.cell(0,0).text = 'Field'
    cvss.cell(0,1).text = 'Value'
    cvss.cell(1,0).text = 'Vector Link'
    cvss.cell(1,1).text = 'https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator?vector=AV:?'
    cvss.cell(2,0).text = 'Base score'
    cvss.cell(2,1).text = 'TBD'
    cvss.cell(3,0).text = 'Severity'
    cvss.cell(3,1).text = 'TBD'
    new.add_paragraph('')
    new.add_paragraph('')
    # Remediation
    new.add_paragraph('Remediation')
    new.add_paragraph('')
    new.add_paragraph('Primary fix - Replace this placeholder remediation with concrete steps.')
    new.add_paragraph('')
    new.add_paragraph('')
    # References
    new.add_paragraph('References')
    new.add_paragraph('https://placeholder.reference')
    new.add_paragraph('')

# Summary Table header
new.add_paragraph('4. Summary Table', style='Heading 2')
new.add_paragraph('')
# Create summary table
summary = new.add_table(rows=1, cols=5)
summary.style = 'Table Grid'
headers = ['ID', 'Title', 'Target', 'Severity', 'CVSS Score']
for ci, h in enumerate(headers):
    summary.cell(0,ci).text = h
for i in range(1, 11):
    row = summary.add_row()
    row_cells = row.cells
    row_cells[0].text = f"F-{i:02d}"
    row_cells[1].text = f"Finding placeholder {i}"
    row_cells[2].text = f"Target_{i}"
    row_cells[3].text = 'TBD'
    row_cells[4].text = 'TBD'

new.save(out_path)
print('Saved:', out_path)
