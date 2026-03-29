# VM Auto-Scaling to GCP — Assignment 3

## Overview
A local Ubuntu VM (VirtualBox) monitors its own CPU and RAM every 10 seconds.
When usage exceeds 75%, Terraform automatically provisions a new VM on Google Cloud Platform.

## Project Structure
```
autoscale/
  app.py              ← Flask web application (sample workload)
  monitor.py          ← Resource monitoring script (psutil)
  scaler.py           ← Auto-scale trigger (calls Terraform)
  gcp-key.json        ← GCP credentials (NOT committed to Git)
  terraform/
    main.tf           ← GCP VM + firewall resource definition
    variables.tf      ← Input variables (project ID, region, zone)
    outputs.tf        ← Outputs (public IP of provisioned VM)
```

## How to Run

### 1. Start the Flask app
```bash
python3 app.py &
```

### 2. Start the monitor
```bash
python3 monitor.py
```

### 3. Trigger CPU load (in a second terminal)
```bash
stress --cpu 4 --timeout 60s
```

### 4. Watch the monitor detect the breach and provision the GCP VM automatically.

### 5. Get the GCP VM public IP
```bash
cd terraform && terraform output cloud_vm_ip
```

### 6. Cleanup
```bash
terraform destroy -auto-approve
```

## Prerequisites
- VirtualBox + Ubuntu 24.04 VM
- Python 3 + psutil + Flask
- Terraform 1.x
- GCP project with Compute Engine API enabled
- GCP service account JSON key at ~/autoscale/gcp-key.json
- SSH key at ~/.ssh/gcp_vm_key

## Author
Akshay — Cloud Computing Assignment 3
