from preprocess import preprocess_text

question = "WHAT ARE THE COLLEGE TIMINGS???"

result = preprocess_text(question)

print("Original:", question)
print("Processed:", result)