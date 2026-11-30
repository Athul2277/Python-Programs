from pathlib import Path
import shutil

folder = Path("downloads")
categories = {
    "Images": [".jpg", ".png", ".jpeg"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Spreadsheets": [".csv", ".xlsx"],
    "Videos": [".mp4", ".mkv"]
}
for file in folder.iterdir():
    if file.is_file():
        category = next((name for name, exts in categories.items() if file.suffix.lower() in exts), "Others")
        target = folder / category
        target.mkdir(exist_ok=True)
        shutil.move(str(file), str(target / file.name))
