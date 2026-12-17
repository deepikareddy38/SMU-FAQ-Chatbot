from chatbot import get_answer

test_questions = [
    "How can I pay my tuition fees?",
    "How do I register for courses?",
    "When are my final grades posted?",
    "What is quantum computing?"
]

for question in test_questions:
    print("\nQuestion:", question)
    print("Answer:", get_answer(question))