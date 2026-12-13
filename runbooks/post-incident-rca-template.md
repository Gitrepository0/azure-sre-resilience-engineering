# Post-Incident Root Cause Analysis (RCA)

- **Incident ID:** INC-YYYY-XXXX
- **Severity:** SEV-1 / SEV-2
- **Duration:** XX minutes (Impact window)
- **Error Budget Consumed:** XX%

## 1. Executive Summary
Brief summary of customer impact, root cause, and resolution.

## 2. Timeline (UTC)
| Time | Event |
| :--- | :--- |
| `00:00` | Alert triggered (`HighErrorBudgetBurnRate`) |
| `00:05` | On-call SRE acknowledged & initiated failover |
| `00:12` | Service restored via secondary region |

## 3. Corrective & Preventive Actions (CAPA)
- [ ] **Action 1:** Add automated chaos test for AZ-1 failure.
- [ ] **Action 2:** Tune HPA minReplicas and pod disruption budgets.
