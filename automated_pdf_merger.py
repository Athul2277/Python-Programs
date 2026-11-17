
from pathlib import Path
from pypdf import PdfWriter

writer = PdfWriter()
files = sorted(Path("pdf_files").glob("*.pdf"))
if not files:
    raise FileNotFoundError("No PDF files found")
for file in files:
    writer.append(str(file))
writer.write("combined_report.pdf")
writer.close()
print("Merged", len(files), "PDF files")
