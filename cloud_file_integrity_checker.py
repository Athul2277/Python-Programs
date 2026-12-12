
import hashlib
from pathlib import Path

def calculate_hash(path):
    digest = hashlib.sha256()
    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            digest.update(chunk)
    return digest.hexdigest()

original = calculate_hash("original_file.zip")
uploaded = calculate_hash("uploaded_file.zip")
print("File integrity:", "Verified" if original == uploaded else "File changed")
