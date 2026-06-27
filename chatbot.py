import nltk
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')

# FAQ Data
faq_questions = [
    "What is your name?",
    "How are you?",
    "What is AI?",
    "What is Python?",
    "What services do you provide?"
]

faq_answers = [
    "I am a chatbot created to answer your questions.",
    "I am fine, thank you!",
    "AI stands for Artificial Intelligence.",
    "Python is a programming language.",
    "We provide AI and software solutions."
]

# Preprocessing function
def preprocess(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

# Prepare data
processed_questions = [preprocess(q) for q in faq_questions]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(processed_questions)

# Chat function
def chatbot_response(user_input):
    user_input = preprocess(user_input)
    user_vec = vectorizer.transform([user_input])
    
    similarity = cosine_similarity(user_vec, X)
    index = similarity.argmax()
    
    return faq_answers[index]

# Run chatbot
print("🤖 Chatbot is ready! Type 'exit' to stop.\n")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break
    
    response = chatbot_response(user_input)
    print("Chatbot:", response)