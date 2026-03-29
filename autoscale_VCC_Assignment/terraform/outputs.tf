output "cloud_vm_ip" {
  value       = google_compute_instance.scaled_vm.network_interface[0].access_config[0].nat_ip
  description = "Public IP address of the auto-scaled GCP VM"
}

output "cloud_vm_name" {
  value       = google_compute_instance.scaled_vm.name
  description = "Name of the provisioned GCP VM"
}

output "cloud_vm_zone" {
  value       = google_compute_instance.scaled_vm.zone
  description = "Zone where the GCP VM was deployed"
}
