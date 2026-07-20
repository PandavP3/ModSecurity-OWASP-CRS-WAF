# Command Injection

## Objective

To test whether ModSecurity can detect operating system command injection attempts.

---

## Target

DVWA → Command Injection

---

## Payload

```bash
127.0.0.1; whoami
```

Alternative Payload

```bash
127.0.0.1 && ls
```

---

## Steps

1. Open the Command Injection page.
2. Enter the payload.
3. Submit the request.

---

## DetectionOnly Mode

Expected Behavior

- Command executes.
- Request is logged.

Typical Rules Triggered

- Rule 932105
- Rule 932115
- Rule 949110

---

## Blocking Mode

Expected Behavior

- HTTP 403 Forbidden
- Command execution prevented.

---

## Screenshot

```
audit-logs/screenshots/command-injection.png
```

---

## Sample Audit Log

```
Rule 932105
Remote Command Execution Attempt

Rule 949110
Inbound Anomaly Score Exceeded

Action:
Intercepted (phase 2)
```

---

## Result

The WAF detected the command injection attempt and prevented command execution by blocking the request.
