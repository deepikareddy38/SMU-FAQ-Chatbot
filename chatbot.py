
import csv
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from preprocess import preprocess_text

# Load FAQ data
with open("data/faqs.csv", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    faqs = list(reader)

# Validate CSV columns
if not faqs or not reader.fieldnames or not {"question", "answer"}.issubset(
    {name.strip().lower() for name in reader.fieldnames}
):
    raise ValueError("CSV must contain question and answer columns.")

# Prepare questions and answers
questions = [faq["question"] for faq in faqs]
processed_questions = [preprocess_text(q) for q in questions]

# Convert questions into TF-IDF vectors
vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(processed_questions)

# Function to find the best answer

def get_answer(user_question):

    # Convert input to lowercase
    question = user_question.lower().strip()

    # Greeting detection
    greetings = ["hi", "hello", "hey", "good morning",
                 "good afternoon", "good evening"]

    if question in greetings:
        return "Hello! Welcome to the Saint Mary's University FAQ Chatbot. How can I help you?"

    # Thank-you detection
    if question in ["thanks", "thank you", "thank you so much"]:
        return "You're welcome! Feel free to ask me anything."

    # Goodbye detection
    if question in ["bye", "goodbye", "see you"]:
        return "Goodbye! Have a great day."

    # FAQ matching
    cleaned_question = preprocess_text(user_question)

    if not cleaned_question:
        return "Please enter a valid question."

    user_vector = vectorizer.transform([cleaned_question])
    scores = cosine_similarity(user_vector, faq_vectors)[0]

    best_index = scores.argmax()
    best_score = scores[best_index]
    
    

    if best_score < 0.65:
        return "Sorry, I couldn't find a relevant answer."

    return faqs[best_index]["answer"]
