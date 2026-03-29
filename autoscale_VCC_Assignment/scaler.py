import subprocess
import os
import logging

# ── Configuration ──────────────────────────────────────────
TERRAFORM_DIR = "/home/akshay/autoscale/terraform"
LOG_FILE      = "/var/log/autoscale_monitor.log"
# ───────────────────────────────────────────────────────────

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)


def run_terraform():
    os.chdir(TERRAFORM_DIR)

    print("[Scaler] Running terraform init...")
    subprocess.run(["terraform", "init"], check=True)

    print("[Scaler] Running terraform apply...")
    result = subprocess.run(
        ["terraform", "apply", "-auto-approve"],
        capture_output=True,
        text=True
    )

    print(result.stdout)
    logging.info("Terraform apply output:\n" + result.stdout)

    if result.returncode == 0:
        print("[Scaler] ✅ Cloud VM provisioned successfully!")
        logging.info("Cloud VM provisioned successfully.")
    else:
        print("[Scaler] ❌ Terraform failed.")
        print(result.stderr)
        logging.error("Terraform error:\n" + result.stderr)


if __name__ == "__main__":
    run_terraform()
