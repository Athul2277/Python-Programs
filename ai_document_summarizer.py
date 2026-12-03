from transformers import pipeline

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
with open("company_report.txt", encoding="utf-8") as file:
    document = file.read()
summary = summarizer(document[:3000], max_length=120, min_length=40, do_sample=False)
print("Document Summary:")
print(summary[0]["summary_text"])
