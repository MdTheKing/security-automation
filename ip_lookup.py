import requests

# The IP we want to investigate
ip = "8.8.8.8"

# Call a free public API — no key needed
url = f"http://ip-api.com/json/{ip}"
response = requests.get(url)

# Convert response into readable data
data = response.json()

# Print the intelligence report
print(f"IP Address : {data['query']}")
print(f"Country    : {data['country']}")
print(f"City       : {data['city']}")
print(f"ISP        : {data['isp']}")
print(f"Status     : {data['status']}")
