import psutil
import os
import time

THRESHOLD = 75
COOLDOWN = 300  # 5 minutes

def get_current_size():
    cmd = "gcloud compute instance-groups managed describe instance-group-1 --region=asia-south2 --format='value(targetSize)'"
    size = os.popen(cmd).read().strip()
    return int(size) if size else 0

def scale_up():
    current_size = get_current_size()
    new_size = current_size + 1

    print(f"Scaling from {current_size} → {new_size}")

    cmd = f"gcloud compute instance-groups managed resize instance-group-1 --size={new_size} --region=asia-south2"
    os.system(cmd)

while True:
    cpu = psutil.cpu_percent(interval=5)
    print(f"CPU Usage: {cpu}%")

    if cpu > THRESHOLD:
        print("⚠️ Threshold exceeded! Triggering scaling...")
        scale_up()
        print(f"Cooldown for {COOLDOWN} seconds...\n")
        time.sleep(COOLDOWN)

    time.sleep(10)
