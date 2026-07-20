# ModSecurity Installation

## Overview

ModSecurity is an open-source Web Application Firewall (WAF) that monitors HTTP requests and protects web applications against common attacks such as SQL Injection, Cross-Site Scripting (XSS), Command Injection, and Local File Inclusion.

---

## Install ModSecurity

```bash
sudo apt install libapache2-mod-security2 -y
```

This installs the ModSecurity module for Apache.

---

## Verify Installation

Check whether the module is loaded.

```bash
apache2ctl -M | grep security2
```

Expected Output

```
security2_module (shared)
```

---

## Enable ModSecurity

Copy the recommended configuration file.

```bash
sudo cp /etc/modsecurity/modsecurity.conf-recommended \
/etc/modsecurity/modsecurity.conf
```

---

## Edit Configuration

Open the configuration file.

```bash
sudo nano /etc/modsecurity/modsecurity.conf
```

Locate

```
SecRuleEngine DetectionOnly
```

Initially keep DetectionOnly mode enabled.

---

## Restart Apache

```bash
sudo systemctl restart apache2
```

---

## Verify Configuration

```bash
grep SecRuleEngine /etc/modsecurity/modsecurity.conf
```

Expected Output

```
SecRuleEngine DetectionOnly
```

Later change it to

```
SecRuleEngine On
```

to enable blocking mode.

---

## Validate Configuration

```bash
sudo apache2ctl configtest
```

Expected Output

```
Syntax OK
```

---

## Useful Log Files

Audit Log

```
/var/log/apache2/modsec_audit.log
```

Apache Error Log

```
/var/log/apache2/error.log
```

Apache Access Log

```
/var/log/apache2/access.log
```

---

## Next Step

Install and configure the OWASP Core Rule Set (CRS).
