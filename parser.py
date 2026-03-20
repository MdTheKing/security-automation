# Open the log file and read every line


with open("log.txt", "r") as file:
    lines = file.readlines()

# Count occurrences of a suspicious keyword
keyword = "failed login"
count = 0

for line in lines:
    if keyword in line:
        count += 1

# Report the finding
print(f"Suspicious event '{keyword}' detected {count} times.")
print(f"Total lines scanned: {len(lines)}")