# OWASP Core Rule Set (CRS) Setup

## Overview

The OWASP Core Rule Set (CRS) is a community-maintained collection of security rules for Web Application Firewalls such as ModSecurity. These rules detect common web attacks including SQL Injection, Cross-Site Scripting (XSS), Command Injection, Local File Inclusion (LFI), and many others.

---

## Install CRS

```bash
sudo apt install modsecurity-crs -y
```

---

## Verify Installation

```bash
ls /usr/share/modsecurity-crs/
```

Expected Output

```
crs-setup.conf
owasp-crs.load
rules/
```

---

## Copy the Recommended Configuration

```bash
sudo cp /etc/modsecurity/crs/crs-setup.conf.example \
/etc/modsecurity/crs/crs-setup.conf
```

> **Note:** On some Linux distributions, the file may already exist as `crs-setup.conf`. If so, this copy step is not required.

---

## Enable CRS

Verify that Apache loads the CRS configuration.

```bash
cat /etc/apache2/mods-enabled/security2.conf
```

You should see references to the CRS configuration and rule files.

---

## Restart Apache

```bash
sudo systemctl restart apache2
```

---

## Verify CRS

Run

```bash
apache2ctl -M | grep security2
```

and

```bash
ls /usr/share/modsecurity-crs/rules | head
```

You should see multiple CRS rule files beginning with

```
REQUEST-
```

or

```
RESPONSE-
```

---

## Test the Rules

Use DVWA to perform attacks such as:

- SQL Injection
- Cross-Site Scripting
- Command Injection
- Local File Inclusion

Detected attacks will appear in

```
/var/log/apache2/modsec_audit.log
```

---

## Next Step

Configure ModSecurity in **DetectionOnly** mode, perform attack testing, and then switch to **Blocking** mode to validate active protection.
