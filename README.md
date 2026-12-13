# Azure SRE & Resilience Engineering

[![Azure](https://img.shields.io/badge/Microsoft_Azure-SRE_%26_BCDR-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)](https://azure.microsoft.com/)
[![Chaos Studio](https://img.shields.io/badge/Chaos_Engineering-Azure_Chaos_Studio-EF4444?style=for-the-badge)](https://azure.microsoft.com/products/chaos-studio)
[![SLO](https://img.shields.io/badge/Observability-SLI_%2F_SLO_%2F_Error_Budget-F59E0B?style=for-the-badge)](https://prometheus.io/)

Production-grade **Site Reliability Engineering (SRE)** architecture for Azure workloads: **SLI/SLO & Error Budget** enforcement, automated **Backup & Disaster Recovery (BCDR)**, **Availability Zone / Regional Failover**, **Chaos Engineering**, and **automated Post-Incident RCA**.

---

## Resilience & Failover Architecture

```mermaid
flowchart TB
    TRAFFIC["Azure Front Door / Traffic Manager"] --> PRIMARY["Primary Region (East US 2)\nMulti-AZ AKS + Zone-Redundant DB"]
    TRAFFIC -.->|Automated Health Failover| SECONDARY["Secondary Region (Central US)\nWarm Standby + Geo-Replicated DB"]
    PRIMARY -->|Telemetry| MON["Azure Monitor + Prometheus"]
    MON -->|SLO Burn-Rate Alert| INCIDENT["Automated Incident & Pager"]
    CHAOS["Azure Chaos Studio\n(AZ Failure Simulation)"] -->|Fault Injection| PRIMARY
    PRIMARY -->|Scheduled Snapshots| VAULT["Azure Backup & Recovery Vault"]
```

## SLI / SLO Targets

| Service Tier | SLI Metric | SLO Target | Monthly Error Budget |
| :--- | :--- | :---: | :---: |
| **Tier-0 Payment API** | HTTP 5xx-free availability | `99.99%` | `4.32 mins` |
| **Tier-1 Customer Portal** | p95 Latency `< 300ms` | `99.90%` | `43.2 mins` |
| **Async Event Workers** | Dead-letter rate `< 0.1%` | `99.50%` | `3.6 hours` |

## Repository Structure

```text
azure-sre-resilience-engineering/
├── slo-policies/
│   └── aks-api-slo.yaml
├── chaos-experiments/
│   └── az-failover-experiment.json
├── runbooks/
│   └── post-incident-rca-template.md
├── scripts/
│   └── check_error_budget.py
├── .gitignore
└── README.md
```

## Quick Start
```bash
python3 scripts/check_error_budget.py --slo 99.9 --bad-minutes 12
```
