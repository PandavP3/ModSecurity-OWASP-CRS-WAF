# Local File Inclusion (LFI)

## Objective

To verify that ModSecurity detects Local File Inclusion attacks using the OWASP CRS.

---

## Target

DVWA → File Inclusion

---

## Payload

```
../../../../../../etc/passwd
```

---

## Steps

1. Open the File Inclusion module.
2. Modify the page parameter.
3. Submit the request.

---

## DetectionOnly Mode

Expected Behavior

- Request reaches DVWA.
- Attack is logged.

Typical Rules Triggered

- Rule 930100
- Rule 930110
- Rule 930120
- Rule 932160
- Rule 949110

---

## Blocking Mode

Expected Behavior

- HTTP 403 Forbidden
- File access denied.

---

## Screenshot

```
audit-logs/screenshots/lfi.png
```

---

## Sample Audit Log

```
Rule 930100
Path Traversal Attack

Rule 930120
OS File Access Attempt

Rule 949110
Inbound Anomaly Score Exceeded

Action:
Intercepted (phase 2)
```

---

## Result

The OWASP CRS detected the directory traversal attempt and ModSecurity blocked access to sensitive system files.
