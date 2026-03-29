terraform {
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

provider "google" {
  credentials = file(var.credentials_file)
  project     = var.project_id
  region      = var.region
}

# ── GCP Compute Engine VM ────────────────────────────────
resource "google_compute_instance" "scaled_vm" {
  name         = "autoscale-vm"
  machine_type = "e2-micro"
  zone         = var.zone

  boot_disk {
    initialize_params {
      image = "debian-cloud/debian-11"
    }
  }

  network_interface {
    network = "default"
    access_config {}   # Assigns a public IP automatically
  }

  # Inject SSH public key so we can connect after provisioning
  metadata = {
    ssh-keys = "akshay:${file("/home/akshay/.ssh/gcp_vm_key.pub")}"
  }

  # Startup script — runs automatically when the VM first boots
  metadata_startup_script = <<-SCRIPT
    #!/bin/bash
    apt update -y
    apt install -y nginx
    echo "<h1>Auto-Scaled Cloud VM is Running!</h1><p>Provisioned automatically by Terraform via local VM threshold trigger.</p>" > /var/www/html/index.html
    systemctl start nginx
    systemctl enable nginx
  SCRIPT

  tags = ["http-server"]
}

# ── Firewall Rule — allow HTTP traffic ───────────────────
resource "google_compute_firewall" "allow_http" {
  name    = "allow-http-autoscale"
  network = "default"

  allow {
    protocol = "tcp"
    ports    = ["80", "5000"]
  }

  source_ranges = ["0.0.0.0/0"]
  target_tags   = ["http-server"]
}
