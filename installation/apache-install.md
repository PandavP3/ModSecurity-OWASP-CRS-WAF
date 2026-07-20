# Apache2 Installation

## Overview

Apache HTTP Server is an open-source web server used to host web applications. In this project, Apache serves the DVWA application and integrates with ModSecurity to inspect incoming HTTP requests.

---

## Update Package Repository

```bash
sudo apt update
```

Updates the local package index to ensure the latest software versions are available.

---

## Install Apache2

```bash
sudo apt install apache2 -y
```

This installs the Apache web server along with all required dependencies.

---

## Verify Installation

Check the Apache service:

```bash
sudo systemctl status apache2
```

Expected output:

```
Active: active (running)
```

---

## Enable Apache at Boot

```bash
sudo systemctl enable apache2
```

---

## Verify Apache

Open a browser and visit

```
http://localhost
```

or

```
http://<server-ip>
```

You should see the Apache default welcome page.

---

## Useful Commands

Start Apache

```bash
sudo systemctl start apache2
```

Stop Apache

```bash
sudo systemctl stop apache2
```

Restart Apache

```bash
sudo systemctl restart apache2
```

Reload Configuration

```bash
sudo systemctl reload apache2
```

Check Configuration

```bash
sudo apache2ctl configtest
```

Expected Output

```
Syntax OK
```

---

## Installed Version

```bash
apache2 -v
```

Example

```
Apache/2.4.x
```

---

## Next Step

Proceed with installing ModSecurity.
