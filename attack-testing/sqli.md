# SQL Injection (SQLi)

## Objective

To verify that ModSecurity and the OWASP Core Rule Set (CRS) can detect and block SQL Injection attacks.

---

## Target

DVWA → SQL Injection Module

---

## Payload

```sql
1' OR '1'='1
```

---

## Steps

1. Open DVWA.
2. Navigate to **SQL Injection**.
3. Enter the payload in the User ID field.
4. Submit the request.

---

## DetectionOnly Mode

Expected Behavior

- Request reaches DVWA.
- Attack is logged.
- No blocking occurs.

Typical Rules Triggered

- Rule 942100 – SQL Injection Attack Detected via libinjection
- Rule 949110 – Inbound Anomaly Score Exceeded
- Rule 980130 – Attack Summary

---

## Blocking Mode

Expected Behavior

- Request is intercepted.
- HTTP 403 Forbidden is returned.
- Attack does not reach the application.

---

## Screenshot

```
audit-logs/screenshots/sqli.png
```

---

## Sample Audit Log

```
Rule 942100
SQL Injection Attack Detected via libinjection

Rule 949110
Inbound Anomaly Score Exceeded

Action:
Intercepted (phase 2)

HTTP Status:
403 Forbidden
```

---

## Result

ModSecurity successfully detected and blocked the SQL Injection attempt using the OWASP CRS.
