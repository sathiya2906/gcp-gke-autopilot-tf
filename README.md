# gcp-gke-autopilot-tf

A hardened **GCP Terraform** blueprint defining a custom **VPC** (auto-create subnets disabled), **Private Google Access**, and a **GKE Autopilot** cluster configured with private nodes and **Workload Identity**.

**Deployment Status:** `Not deployed` (zero GCP spend). Validated offline with `terraform validate` and automated Python policy tests.

## Architecture Flowchart
```mermaid
flowchart TD
  VPC["Custom VPC (auto_create_subnetworks = false)"] --> SUB["Subnet 10.20.0.0/20 (asia-south1)"]
  SUB --> PGA["Private Google Access = true"]
  SUB --> GKE["GKE Autopilot Cluster"]
  GKE --> PN["Private Cluster Nodes Enabled"]
  GKE --> WI["Workload Identity Pool (<project>.svc.id.goog)"]
```

## Security Guardrails Enforced
- Eliminates default auto-mode subnets in favor of an explicit CIDR range.
- Enables Private Google Access so pods/nodes reach Google APIs without public IPs.
- Configures private worker nodes and Workload Identity federation instead of static service-account JSON keys.

## Offline Validation
```bash
terraform init -backend=false
terraform validate
python -m pytest -v
```

## License
MIT License — Copyright (c) 2026 Sathiyapriya S.
