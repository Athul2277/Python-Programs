
import subprocess
import platform
import re

host = "google.com"
option = "-n" if platform.system() == "Windows" else "-c"
result = subprocess.run(["ping", option, "4", host], capture_output=True, text=True)
times = re.findall(r"time[=<]([\d.]+)\s*ms", result.stdout)
if times:
    values = [float(value) for value in times]
    print("Average latency:", round(sum(values) / len(values), 2), "ms")
    print("Minimum latency:", min(values), "ms")
else:
    print("Host unreachable or ping blocked")
