import requests

# Step 1 — Read the log and extract unique IPs
with open("log.txt", "r") as file:
    lines = file.readlines()

suspicious_ips = []

for line in lines:
    if "failed login" in line:
        # Extract IP — it's always the last word on the line
        ip = line.strip().split(" ")[-1]
        if ip not in suspicious_ips:
            suspicious_ips.append(ip)

print(f"Suspicious IPs found: {suspicious_ips}\n")

# Step 2 — Investigate each IP automatically
for ip in suspicious_ips:
    url = f"http://ip-api.com/json/{ip}"
    response = requests.get(url)
    data = response.json()

    print(f"--- Investigation Report: {ip} ---")
    
    if data['status'] == 'success':
        print(f"Country : {data['country']}")
        print(f"City    : {data['city']}")
        print(f"ISP     : {data['isp']}")
    else:
        print(f"Result  : Private or unresolvable IP — internal network address")
    print()