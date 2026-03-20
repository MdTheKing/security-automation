# Detection Engine — Rule Based

with open("log.txt", "r") as file:
    lines = file.readlines()

# Track failed and successful logins per IP
failed = {}
success = {}

for line in lines:
    ip = line.strip().split(" ")[-1]
    
    if "failed login" in line:
        failed[ip] = failed.get(ip, 0) + 1
    
    if "successful login" in line:
        success[ip] = success.get(ip, 0) + 1

# ── RULE 1: Brute Force Detection ──────────────────────
print("=== RULE 1: Brute Force Detection ===")
for ip, count in failed.items():
    if count > 3:
        print(f"[ALERT] Brute force detected — {ip} failed {count} times")
    else:
        print(f"[OK]    {ip} — {count} failed attempt(s), below threshold")

# ── RULE 2: Compromise Detection ───────────────────────
print("\n=== RULE 2: Successful Login After Failures ===")
for ip in success:
    if ip in failed and failed[ip] >= 2:
        print(f"[CRITICAL] Potential breach — {ip} failed {failed[ip]} times then logged in successfully")
    else:
        print(f"[OK]    {ip} — clean successful login")