from docx import Document

sample_path = r"c:\study material\pts\pts-repo\Sample Penetration Test Report - Lab Environment (2).docx"
out_path = r"c:\study material\pts\pts-repo\Penetration Test Report - Lab Environment - 10 Findings.docx"

doc = Document(sample_path)
new = Document()

# find start index where findings begin
start_idx = None
for i, p in enumerate(doc.paragraphs):
    if p.text.strip().startswith('F-01'):
        start_idx = i
        break
if start_idx is None:
    start_idx = 52

# copy leading paragraphs
for p in doc.paragraphs[:start_idx]:
    style_name = p.style.name if p.style is not None else None
    try:
        available_style_names = [s.name for s in new.styles]
        if style_name and style_name in available_style_names:
            new.add_paragraph(p.text, style=style_name)
        else:
            new.add_paragraph(p.text)
    except Exception:
        new.add_paragraph(p.text)

# copy first two tables if present
if len(doc.tables) >= 2:
    for ti in (0,1):
        t = doc.tables[ti]
        new_t = new.add_table(rows=0, cols=len(t.rows[0].cells))
        new_t.style = 'Table Grid'
        for r in t.rows:
            row_cells = new_t.add_row().cells
            for ci, c in enumerate(r.cells):
                row_cells[ci].text = c.text
        new.add_paragraph()

# Define 10 realistic example findings
findings = [
    {
        'id': 'F-01',
        'title': 'SQL Injection in search endpoint',
        'target': 'http://TARGET1:8080/search?q={input}',
        'description': 'Unsanitized user input in the search parameter allows SQL Injection leading to data exfiltration.',
        'steps': ['Open the search page.', 'Inject payload: "\' OR 1=1 --" into the q parameter.', 'Observe that results are returned for all records, indicating injection.'],
        'figures': ['Figure: Query response showing database error', 'Figure: Proof-of-concept SQL output'],
        'cvss': {'vector': 'AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H', 'score':'9.8','severity':'Critical'},
        'remediation': 'Use parameterized queries / prepared statements and validate or sanitize inputs server-side.',
        'references': 'https://owasp.org/www-community/attacks/SQL_Injection'
    },
    {
        'id': 'F-02',
        'title': 'Reflected XSS in feedback form',
        'target': 'http://TARGET2:3000/feedback?msg={input}',
        'description': 'User-supplied input is reflected without encoding, allowing execution of arbitrary scripts in victims\' browsers.',
        'steps': ['Navigate to feedback form.', 'Submit payload: <script>alert(1)</script> in the message field.', 'Payload is reflected in response and executes.'],
        'figures': ['Figure: Payload reflected in response'],
        'cvss': {'vector': 'AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:L/A:N', 'score':'6.1','severity':'Medium'},
        'remediation': 'Perform proper output encoding and input validation; use contextual escaping.',
        'references': 'https://owasp.org/www-community/attacks/xss/'
    },
    {
        'id': 'F-03',
        'title': 'Stored XSS in user profile',
        'target': 'http://TARGET1:8080/profile',
        'description': 'Malicious scripts can be stored in profile fields and executed when other users view the profile.',
        'steps': ['Edit profile bio and include payload.', 'Save and view profile as another user.', 'Payload executes in the viewer\'s browser.'],
        'figures': ['Figure: Stored payload in profile', 'Figure: Alert triggered on profile view'],
        'cvss': {'vector': 'AV:N/AC:L/PR:N/UI:R/S:U/C:H/I:H/A:N', 'score':'7.5','severity':'High'},
        'remediation': 'Apply output encoding and sanitize stored content; consider content security policy.',
        'references': 'https://owasp.org/www-community/attacks/xss/'
    },
    {
        'id': 'F-04',
        'title': 'Broken Authentication - session fixation',
        'target': 'http://TARGET3:8000/login',
        'description': 'Session identifiers are not rotated after authentication, allowing session fixation attacks.',
        'steps': ['Authenticate using a known session id set by an attacker.', 'Access protected resources while the victim uses the attacker\'s session id.'],
        'figures': ['Figure: Session cookie before and after login'],
        'cvss': {'vector': 'AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N', 'score':'7.5','severity':'High'},
        'remediation': 'Rotate session identifiers on authentication and set secure cookie attributes (HttpOnly, Secure, SameSite).',
        'references': 'https://owasp.org/www-project-top-ten/2017/A2_2017-Broken_Authentication'
    },
    {
        'id': 'F-05',
        'title': 'Insecure Direct Object Reference (IDOR)',
        'target': 'http://TARGET2:3000/orders/{order_id}',
        'description': 'Authorization missing on object endpoints allows access to other users\' orders by changing the id parameter.',
        'steps': ['Create an order and note its id.', 'Modify the id in the URL to another numeric id.', 'Observe order details for which you are not authorized.'],
        'figures': ['Figure: Accessing another user\'s order'],
        'cvss': {'vector': 'AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N', 'score':'7.5','severity':'High'},
        'remediation': 'Enforce authorization checks that verify ownership before returning objects.',
        'references': 'https://owasp.org/www-community/attacks/Access_control_vulnerability'
    },
    {
        'id': 'F-06',
        'title': 'Cross-Site Request Forgery (CSRF)',
        'target': 'http://TARGET1:8080/settings',
        'description': 'State-changing endpoints do not implement CSRF protections, allowing forged requests from attacker-controlled sites.',
        'steps': ['Host a malicious HTML form that submits to the settings endpoint.', 'Trick an authenticated user into visiting the page.', 'Observe the state change performed without user intent.'],
        'figures': ['Figure: Malicious form used for CSRF'],
        'cvss': {'vector': 'AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:L/A:L', 'score':'6.1','severity':'Medium'},
        'remediation': 'Implement anti-CSRF tokens and ensure same-site cookie attributes.',
        'references': 'https://owasp.org/www-community/attacks/csrf'
    },
    {
        'id': 'F-07',
        'title': 'Sensitive Data Exposure - plain text passwords',
        'target': 'http://TARGET3:8000/api/users',
        'description': 'Passwords are stored and transmitted in cleartext or using weak hashing, exposing user credentials.',
        'steps': ['Register a user and intercept traffic with a proxy.', 'Observe password transmitted in cleartext or stored in DB in cleartext.'],
        'figures': ['Figure: Intercepted request showing plaintext password'],
        'cvss': {'vector': 'AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N', 'score':'7.5','severity':'High'},
        'remediation': 'Use TLS for all transport and store passwords with a strong adaptive hash (bcrypt/argon2).',
        'references': 'https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure'
    },
    {
        'id': 'F-08',
        'title': 'Security Misconfiguration - directory listing',
        'target': 'http://TARGET4:8081/',
        'description': 'Web server directory listing is enabled exposing source files and configuration.',
        'steps': ['Navigate to root directory.', 'Observe directory listing with sensitive files.'],
        'figures': ['Figure: Directory listing output'],
        'cvss': {'vector': 'AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N', 'score':'5.3','severity':'Medium'},
        'remediation': 'Disable directory listing and remove or protect sensitive files from public root.',
        'references': 'https://owasp.org/www-project-top-ten/2017/A6_2017-Security_Misconfiguration'
    },
    {
        'id': 'F-09',
        'title': 'Using Components with Known Vulnerabilities',
        'target': 'http://TARGET2:3000/',
        'description': 'Application depends on an outdated library with known CVEs, exposing the app to remote code execution or other issues.',
        'steps': ['Inspect package manifest or dependencies.', 'Identify version with published CVEs.'],
        'figures': ['Figure: Vulnerable dependency list'],
        'cvss': {'vector': 'AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H', 'score':'7.5','severity':'High'},
        'remediation': 'Update vulnerable components to patched versions and monitor dependency advisories.',
        'references': 'https://oss-sec.example.com'
    },
    {
        'id': 'F-10',
        'title': 'Clickjacking via missing X-Frame-Options',
        'target': 'http://TARGET1:8080/dashboard',
        'description': 'Missing frame-ancestors or X-Frame-Options allows the site to be framed and potentially clickjacked.',
        'steps': ['Create an attacker page that frames the dashboard.', 'Load page in victim\'s browser and observe UI actions captured by attacker overlay.'],
        'figures': ['Figure: Dashboard framed on attacker page'],
        'cvss': {'vector': 'AV:N/AC:H/PR:N/UI:R/S:U/C:L/I:L/A:N', 'score':'4.3','severity':'Low'},
        'remediation': 'Set appropriate X-Frame-Options or CSP frame-ancestors headers to prevent framing.',
        'references': 'https://owasp.org/www-community/attacks/Clickjacking'
    }
]

# Build findings into new document
figure_counter = 1
for f in findings:
    new.add_paragraph(f['id'], style='Heading 3')
    new.add_paragraph(f"Title: {f['title']}")
    new.add_paragraph('')
    new.add_paragraph(f"Target: {f['target']}")
    new.add_paragraph('')
    new.add_paragraph('')
    new.add_paragraph('')
    new.add_paragraph('Description')
    new.add_paragraph('')
    new.add_paragraph(f['description'])
    new.add_paragraph('')
    new.add_paragraph('')
    new.add_paragraph('Steps to Reproduce')
    new.add_paragraph('')
    for step in f['steps']:
        new.add_paragraph(step)
    new.add_paragraph('')
    new.add_paragraph('')
    new.add_paragraph('Evidence')
    new.add_paragraph('')
    for cap in f['figures']:
        new.add_paragraph(f"Figure {figure_counter}: {cap}")
        new.add_paragraph('')
        figure_counter += 1
    new.add_paragraph('')
    new.add_paragraph('CVSS 3.1 Score')
    new.add_paragraph('')
    cvss = new.add_table(rows=4, cols=2)
    cvss.style = 'Table Grid'
    cvss.cell(0,0).text = 'Field'
    cvss.cell(0,1).text = 'Value'
    cvss.cell(1,0).text = 'Vector Link'
    cvss.cell(1,1).text = f"https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator?vector={f['cvss']['vector']}&version=3.1"
    cvss.cell(2,0).text = 'Base score'
    cvss.cell(2,1).text = f["cvss"]["score"]
    cvss.cell(3,0).text = 'Severity'
    cvss.cell(3,1).text = f['cvss']['severity']
    new.add_paragraph('')
    new.add_paragraph('')
    new.add_paragraph('Remediation')
    new.add_paragraph('')
    new.add_paragraph(f['remediation'])
    new.add_paragraph('')
    new.add_paragraph('')
    new.add_paragraph('References')
    new.add_paragraph(f['references'])
    new.add_paragraph('')

# Summary table header
new.add_paragraph('4. Summary Table', style='Heading 2')
new.add_paragraph('')
summary = new.add_table(rows=1, cols=5)
summary.style = 'Table Grid'
headers = ['ID', 'Title', 'Target', 'Severity', 'CVSS Score']
for ci, h in enumerate(headers):
    summary.cell(0,ci).text = h
for f in findings:
    row = summary.add_row().cells
    row[0].text = f['id']
    row[1].text = f['title']
    row[2].text = f['target']
    row[3].text = f['cvss']['severity']
    row[4].text = f['cvss']['score']

new.save(out_path)
print('Saved:', out_path)
