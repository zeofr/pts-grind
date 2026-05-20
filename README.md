# pts-grind
9c9qrqlrg
drive link : https://drive.google.com/drive/folders/1pHdHzC3ke-r4lKjcVQ-2B2yFuRIGAtSZ
https://claude.ai/share/a25bc641-4305-4c09-9ead-6b70ec9fec3a
https://claude.ai/share/a25bc641-4305-4c09-9ead-6b70ec9fec3a


# Step 1 — find live hosts
nmap -sn 192.168.20.0/24

# Step 2 — port scan live hosts (replace X with each live IP)
nmap -sV -sC -p- 192.168.20.X

---

## Lab Walkthrough — Phases 1–7 (Prettified)

### Phase 1: Setup

1. Download and extract the lab executable from the Proton Drive link (password: `lab$@MSRIT`).
2. Run the lab on an Ubuntu 24.04 host — the lab likely launches Docker containers or VMs that host the three targets.
3. Confirm your machine is on or can reach the 192.168.20.0/24 subnet:

```bash
# show network interfaces and addresses
ip a

# quick ping to the subnet gateway (if known)
ping -c 3 192.168.20.1
```

Notes:
- If the lab spins up containers, you might see Docker containers with `docker ps`.
- If it uses VMs, confirm their network settings (bridge/NAT) so your host can reach 192.168.20.0/24.

---

### Phase 2: Enumeration (Discovery)

Step 1 — Find live hosts:

```bash
nmap -sn 192.168.20.0/24
```

Step 2 — Port scan each live host (replace X with each live IP):

```bash
nmap -sV -sC -p- 192.168.20.X
```

For each live host record:
- IP address
- Open ports
- Service/app and version (from `-sV`)

This information populates the **§3.2 Target Summary** table in your report.

---

### Phase 3: Identify the Applications

Based on open ports, browse to each target at `http://192.168.20.X:<port>` and identify the app:

- OWASP Juice Shop — Angular SPA; home shows the shop; scoreboard at `/#/score-board` (hidden).
- DVWA — PHP login page with title containing "Damn Vulnerable Web Application".
- WebGoat (or similar Java app) — accessible under `/WebGoat` or similar path.

Tip: Navigate directly to `http://192.168.20.X:<port>/#/score-board` to find Juice Shop scoreboard.

---

### Phase 4: Exploitation (Examples & Payloads)

Common vulnerabilities and example payloads to try:

- XSS (Cross-Site Scripting):

```html
<iframe src="javascript:alert('xss')">
```

- SQL Injection (try in login fields):

```
sql' OR 1=1 --
' OR '1'='1
admin'--
```

- Broken Access Control:
	- Try accessing admin pages directly: `/admin`, `/administrator`, `/#/administration`.
	- Alter URL parameters (`userId=2` -> `userId=1`).

Intercept and modify traffic with Burp Suite while you browse.

---

### Tools & Common Commands

- Burp Suite (intercept/modify): `burpsuite`
- Gobuster (directory discovery):

```bash
gobuster dir -u http://192.168.20.X:PORT -w /usr/share/wordlists/dirb/common.txt
```

- Nikto (web scanner):

```bash
nikto -h http://192.168.20.X:PORT
```

---

### Phase 5: Evidence Collection

For each exploited vulnerability collect:

- Screenshot showing URL/parameter and result (name files like `F-01-screenshot-1.png`).
- Exact payload used.
- If scoring (Juice Shop), register with your USN as username so it appears on the scoreboard screenshot.

---

### Phase 6: CVSS Scoring

Use the NVD calculator: https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator

For each finding fill in:
- AV (Attack Vector): Network = N, Local = L
- AC (Complexity): Low = L, High = H
- PR (Privileges Required): None = N, Low = L, High = H
- UI (User Interaction): None = N, Required = R
- S (Scope): Unchanged = U, Changed = C
- C/I/A (Impact): None = N, Low = L, High = H

The calculator returns the vector string and score (e.g. `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:L`).

---

### Phase 7: Write the Report (Finding Template)

For each finding use the structure below (example entry):

**Finding ID:** F-01

**Title:** SQL Injection in Login Form

**Target:** http://192.168.20.X:PORT/login

**Vulnerability type:** SQL Injection

**Description:**
The login form passes unsanitised user input directly into a SQL query. An attacker can bypass authentication by injecting SQL logic into the username field.

**Evidence:**
- Payload: `admin'--`
- Screenshot: `F-01-screenshot-1.png`

**CVSS:**
`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:L` — 9.1 Critical

**Remediation:**
- Use parameterised queries / prepared statements
- Validate and sanitise all user inputs server-side
- Enforce least-privilege DB accounts
- Re-test with the same payload and confirm it is rejected

**References:**
- https://owasp.org/www-community/attacks/SQL_Injection
- https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator

---

### Recommended Order of Attack (Quick Workflow)

1. `nmap -sn` to find live hosts
2. `nmap -sV -sC -p-` to enumerate services
3. Open each target in browser and register accounts with your USN
4. Find Juice Shop scoreboard (`/#/score-board`) and capture screenshot
5. Use Burp Suite passively while browsing
6. Perform focused tests (XSS, SQLi, broken access control) and collect evidence
7. Write findings as you go (do at least 2–3 findings per target)

---

