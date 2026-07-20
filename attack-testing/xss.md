# Cross-Site Scripting (XSS)

## Objective

To validate ModSecurity's ability to detect and prevent reflected Cross-Site Scripting attacks.

---

## Target

DVWA → XSS (Reflected)

---

## Payload

```html
<script>alert("XSS")</script>
```

---

## Steps

1. Navigate to the XSS module.
2. Enter the payload.
3. Submit the request.

---

## DetectionOnly Mode

Expected Behavior

- JavaScript executes.
- ModSecurity logs the request.

Typical Rules Triggered

- Rule 941100
- Rule 941110
- Rule 941160
- Rule 949110

---

## Blocking Mode

Expected Behavior

- HTTP 403 Forbidden
- JavaScript is not executed.

---

## Screenshot

```
audit-logs/screenshots/xss.png
```

---

## Sample Audit Log

```
Rule 941100
Cross Site Scripting Attack Detected

Rule 949110
Inbound Anomaly Score Exceeded

Action:
Intercepted (phase 2)
```

---

## Result

The OWASP CRS successfully identified the malicious script and ModSecurity blocked the request before it reached the application.
