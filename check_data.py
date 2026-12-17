
import csv

with open("data/faqs.csv", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    faqs = list(reader)

print("Total FAQs:", len(faqs))
print("CSV Columns:", reader.fieldnames)

for i, faq in enumerate(faqs, start=1):
    print(f"\n{i}. Question: {faq['question']}")
    print(f"   Answer: {faq['answer']}")

print("\nDataset checking completed!")
