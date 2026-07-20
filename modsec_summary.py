import re
from pathlib import Path

LOG_FILE = "/var/log/apache2/modsec_audit.log"   # Change to your log file

with open(LOG_FILE, "r", errors="ignore") as f:
    log = f.read()

patterns = {
    "Timestamp": r"\[(.*?)\]",
    "Request": r"(GET|POST|PUT|DELETE)\s+([^\s]+)",
    "Response": r"HTTP/1\.1\s+(\d+\s+[A-Za-z ]+)",
    "Rule ID": r'\[id "(\d+)"\]',
    "Message": r'\[msg "(.*?)"\]',
    "Severity": r'\[severity "(.*?)"\]',
    "URI": r'\[uri "(.*?)"\]',
    "Host": r'Host:\s*([^\n]+)',
    "Engine Mode": r'Engine-Mode:\s*"([^"]+)"',
    "Action": r'Action:\s*(.*)',
    "Score": r'Total Score:\s*(\d+)',
}

print("="*60)
print("      MODSECURITY AUDIT LOG SUMMARY")
print("="*60)

for key, pattern in patterns.items():
    m = re.search(pattern, log, re.DOTALL)
    if m:
        if len(m.groups()) == 1:
            print(f"{key:15}: {m.group(1)}")
        else:
            print(f"{key:15}: {' '.join(m.groups())}")

print("\nDetected Rules")
print("-"*60)
seen=set()
for rid,msg in re.findall(r'\[id "(\d+)"\].*?\[msg "(.*?)"\]', log):
    if rid not in seen:
        seen.add(rid)
        print(f"Rule {rid} -> {msg}")

print("\nInterpretation")
print("-"*60)
rule_help = {
    "920350":"Host header uses numeric IP.",
    "930100":"Path Traversal / LFI detected.",
    "930110":"Directory Traversal detected.",
    "930120":"OS file access attempt.",
    "932105":"Unix Command Injection.",
    "932115":"Windows Command Injection.",
    "941100":"XSS detected.",
    "941110":"Script tag detected.",
    "941160":"HTML Injection.",
    "942100":"SQL Injection detected.",
    "949110":"Request BLOCKED (Anomaly threshold exceeded).",
    "980130":"Attack summary / correlation."
}

for rid in seen:
    if rid in rule_help:
        print(f"{rid}: {rule_help[rid]}")
