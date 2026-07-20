# 🛡️ ModSecurity + OWASP CRS Web Application Firewall (WAF)

An open-source Web Application Firewall (WAF) implementation using **Apache2**, **ModSecurity**, and the **OWASP Core Rule Set (CRS)** to protect a vulnerable web application (DVWA) against common web attacks.

This project demonstrates the complete deployment, configuration, testing, and analysis of ModSecurity operating in both **DetectionOnly** and **Blocking** modes.

---

## 📌 Project Overview

This project was built as a hands-on cybersecurity lab to understand how Web Application Firewalls protect web applications from common attacks.

The lab covers:

- Installing and configuring Apache2
- Deploying ModSecurity
- Integrating the OWASP Core Rule Set (CRS)
- Testing attacks against DVWA
- Analyzing ModSecurity Audit Logs
- Comparing DetectionOnly and Blocking modes

---

## 🏗️ Architecture

```
                +----------------+
                |     Client     |
                +--------+-------+
                         |
                         |
                HTTP/HTTPS Request
                         |
                         ▼
                +----------------+
                |    Apache2      |
                +--------+-------+
                         |
                         ▼
                +----------------+
                |  ModSecurity   |
                +--------+-------+
                         |
           +-------------+--------------+
           |                            |
           | Allowed                    | Blocked
           ▼                            ▼
      DVWA Application            HTTP 403 Forbidden
```

---

# Technologies Used

- Ubuntu 24.04
- Apache2
- ModSecurity 2.9.x
- OWASP Core Rule Set (CRS)
- DVWA (Damn Vulnerable Web Application)
- PHP
- MySQL
- Linux

---

# Features

- Apache Web Server setup
- ModSecurity installation
- OWASP CRS integration
- DetectionOnly Mode
- Blocking Mode
- Audit Log Analysis
- SQL Injection Detection
- Cross-Site Scripting (XSS) Detection
- Command Injection Detection
- Local File Inclusion (LFI) Detection

---

# Repository Structure

```
ModSecurity-OWASP-CRS-WAF/
│
├── README.md
│
├── installation/
│   ├── apache-install.md
│   ├── modsecurity-install.md
│   └── crs-setup.md
│
├── configurations/
│   ├── apache.conf
│   ├── modsecurity.conf
│   └── crs-setup.conf
│
├── attack-testing/
│   ├── sqli.md
│   ├── xss.md
│   ├── command-injection.md
│   └── lfi.md
│
├── audit-logs/
│   └── screenshots/
│
├── diagrams/
│
└── report/
```

---

# Attack Demonstrations

## SQL Injection (SQLi)

Payload Example

```sql
1' OR '1'='1
```

**Detection**

- Rule ID: 942100
- Attack Type: SQL Injection
- Detection Engine: libinjection

Screenshot

```
audit-logs/screenshots/sqli.png
```

---

## Cross-Site Scripting (XSS)

Payload

```html
<script>alert("XSS")</script>
```

Detected Rules

- 941100
- 941110
- 941160

Screenshot

```
audit-logs/screenshots/xxs.png
```

---

## Command Injection

Payload

```bash
127.0.0.1; whoami
```

Detected Rules

- 932105
- 932115

Screenshot

```
audit-logs/screenshots/command-injection.png
```

---

## Local File Inclusion (LFI)

Payload

```
../../../../../../etc/passwd
```

Detected Rules

- 930100
- 930110
- 930120

Screenshot

```
audit-logs/screenshots/Local_File_Inclusion.png
```

---

# ModSecurity Modes

## DetectionOnly

- Logs malicious requests
- Does not block traffic
- Useful for tuning rules

```
SecRuleEngine DetectionOnly
```

---

## Blocking Mode

- Detects attacks
- Blocks malicious requests
- Returns HTTP 403 Forbidden

```
SecRuleEngine On
```

---

# Screenshots

Current screenshots included:

- SQL Injection
- Cross Site Scripting
- Command Injection
- Local File Inclusion

More screenshots (audit logs, architecture, workflow, and configuration) will be added in future updates.

---

# Learning Outcomes

Through this project I learned:

- Web Application Firewall (WAF) deployment
- Apache Web Server configuration
- ModSecurity rule engine
- OWASP CRS rule management
- HTTP request inspection
- Web attack detection
- Security log analysis
- OWASP Top 10 attacks
- Linux administration

---

# Future Improvements

- Python-based ModSecurity Log Parser
- Interactive Dashboard
- Rule Visualization
- Attack Statistics
- Log Export (CSV / JSON)
- Docker Deployment
- SIEM Integration (Splunk / ELK)

---

# References

- OWASP Core Rule Set
- ModSecurity Documentation
- Apache HTTP Server Documentation
- DVWA Documentation

---

# Author

**Pradyumna Pandav**

Cybersecurity | SOC | Blue Team | Web Application Security

GitHub: https://github.com/<your-username>

---

⭐ If you found this project useful, consider giving it a star!
