import psutil
import time
import logging
import subprocess

# ── Configuration ──────────────────────────────────────────
CPU_THRESHOLD  = 75.0   # Trigger scale-out if CPU exceeds this %
RAM_THRESHOLD  = 75.0   # Trigger scale-out if RAM exceeds this %
CHECK_INTERVAL = 10     # Seconds between each resource check
SCALE_COOLDOWN = 120    # Minimum seconds between two scale events
LOG_FILE       = "/var/log/autoscale_monitor.log"
# ───────────────────────────────────────────────────────────

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

last_scaled = 0


def check_resources():
    cpu = psutil.cpu_percent(interval=2)
    ram = psutil.virtual_memory().percent
    logging.info(f"CPU: {cpu}% | RAM: {ram}%")
    print(f"[Monitor] CPU: {cpu}% | RAM: {ram}%")
    return cpu, ram


def trigger_scale():
    global last_scaled
    now = time.time()

    if now - last_scaled < SCALE_COOLDOWN:
        print("[Monitor] Cooldown active — skipping scale trigger.")
        return

    logging.warning("THRESHOLD EXCEEDED — Triggering cloud scale-out!")
    print("[Monitor] THRESHOLD EXCEEDED — Triggering Terraform...")

    result = subprocess.run(
        ["python3", "/home/akshay/autoscale/scaler.py"],
        capture_output=True,
        text=True
    )
    print(result.stdout)
    last_scaled = now


if __name__ == "__main__":
    print("[Monitor] Starting resource monitor...")
    print(f"[Monitor] Threshold → CPU: {CPU_THRESHOLD}% | RAM: {RAM_THRESHOLD}%")
    print(f"[Monitor] Check interval: {CHECK_INTERVAL}s | Cooldown: {SCALE_COOLDOWN}s")
    print("-" * 50)

    while True:
        cpu, ram = check_resources()
        if cpu > CPU_THRESHOLD or ram > RAM_THRESHOLD:
            trigger_scale()
        time.sleep(CHECK_INTERVAL)
