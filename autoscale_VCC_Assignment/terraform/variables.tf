variable "project_id" {
  description = "GCP Project ID"
  default     = "autoscale-demo-vcc-assignement"
}

variable "region" {
  description = "GCP region to deploy the VM"
  default     = "us-central1"
}

variable "zone" {
  description = "GCP zone to deploy the VM"
  default     = "us-central1-a"
}

variable "credentials_file" {
  description = "Path to the GCP service account JSON key file"
  default     = "/home/akshay/autoscale/gcp-key.json"
}
