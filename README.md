# Saint Mary's University FAQ Chatbot Using NLP

## Project Overview

This project is an intelligent FAQ Chatbot developed for Saint Mary's University (SMU) using Python and Natural Language Processing (NLP).

It helps students find answers to university-related questions through an interactive web application built with Streamlit.

## Features

- Answers university-related frequently asked questions.
- Text preprocessing using NLTK.
- TF-IDF vectorization.
- Cosine similarity for question matching.
- Greeting, thank-you, and goodbye detection.
- Similarity threshold to avoid unrelated answers.
- Suggested questions.
- Chat history and Clear Chat option.
- Interactive Streamlit web interface.

## Technologies Used

- Python
- NLTK
- Scikit-learn
- TF-IDF
- Cosine Similarity
- Streamlit
- CSV

## Project Structure

```text
SMU-FAQ-Chatbot/
│
├── data/
│   └── faqs.csv
│
├── preprocess.py
├── test_preprocess.py
├── chatbot.py
├── test_chatbot.py
├── check_data.py
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/deepikareddy38/SMU-FAQ-Chatbot.git
```

2. Navigate to the project folder:

```bash
cd SMU-FAQ-Chatbot
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## How It Works

1. The user enters a question.
2. NLTK preprocesses the input text.
3. TF-IDF converts the processed question into numerical vectors.
4. Cosine similarity compares the input question with stored FAQ questions.
5. The chatbot identifies the most similar FAQ.
6. If the similarity score meets the configured threshold, the corresponding answer is displayed; otherwise, a fallback response is returned.

## Testing

Run the chatbot tests:

```bash
python test_chatbot.py
```

Run the preprocessing tests:

```bash
python test_preprocess.py
```

## Future Enhancements

- Support for multiple languages.
- Voice-based interaction.
- Integration with a university database.
- Semantic search using sentence embeddings.

## Author

**Deepika Reddy Kasarla**

B.Tech – Computer Science and Engineering (AI & ML)
