
import re
from collections import Counter

with open("job_description.txt", encoding="utf-8") as file:
    text = file.read().lower()
skills = ["python", "sql", "machine learning", "deep learning", "aws", "docker", "pandas", "tensorflow", "git"]
found = [skill for skill in skills if re.search(r"\b" + re.escape(skill) + r"\b", text)]
print("Skills identified:", found)
print("Total matching skills:", len(found))
