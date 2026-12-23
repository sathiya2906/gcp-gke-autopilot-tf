from pathlib import Path

def test_gke_hardening():
    hcl = Path("main.tf").read_text(encoding="utf-8")
    assert "auto_create_subnetworks = false" in hcl
    assert "private_ip_google_access = true" in hcl
    assert "enable_autopilot = true" in hcl
    assert "enable_private_nodes = true" in hcl
    assert "workload_identity_config" in hcl
