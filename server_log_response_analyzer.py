
import re
from collections import Counter

status_codes = Counter()
with open("server_access.log", encoding="utf-8") as file:
    for line in file:
        match = re.search(r'"\s+(\d{3})\s+', line)
        if match:
            status_codes[match.group(1)] += 1
for code, count in sorted(status_codes.items()):
    print("HTTP", code, ":", count, "requests")
print("Total requests:", sum(status_codes.values()))
