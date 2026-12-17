
# Intelligent College FAQ Chatbot Using NLP

## Project Overview
This project is an intelligent College FAQ Chatbot developed using Python and Natural Language Processing (NLP).

It helps students get answers to frequently asked college-related questions through a simple interactive web interface.

## Features
- Answers college-related FAQs.
- Text preprocessing using NLTK.
- TF-IDF vectorization.
- Cosine similarity for question matching.
- Greeting, thank-you and goodbye detection.
- Suggested questions.
- Chat history and Clear Chat option.
- Streamlit web interface.

## Technologies Used
- Python
- NLTK
- Scikit-learn
- TF-IDF
- Cosine Similarity
- Streamlit
- CSV

## Project Structure

College_Faq_Bot/
- data/
  - faqs.csv
- preprocess.py
- test_preprocess.py
- chatbot.py
- app.py
- requirements.txt
- README.md

## Installation

1. Clone the repository.
2. Open the project folder.
3. Create a virtual environment.
4. Install the required packages.
5. Run the Streamlit application.

## Run the Application

python -m streamlit run app.py

## How It Works

1. The user enters a question.
2. NLTK preprocesses the question.
3. TF-IDF converts the question into numerical vectors.
4. Cosine similarity compares it with stored FAQ questions.
5. The chatbot returns the answer with the highest similarity score.

## Future Enhancements
- Support for multiple languages.
- Voice-based interaction.
- Integration with a college database.
- Semantic search using sentence embeddings.

## Author
Deepika Reddy Kasarla
B.Tech - CSE (AI & ML)
