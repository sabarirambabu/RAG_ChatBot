# 💬 Customer Support RAG Chatbot

A lightweight AI chatbot that answers customer support queries using a custom knowledge base.
Built with Retrieval-Augmented Generation (RAG), vector search, and Gemini API.

---

## 🚀 Features

* AI-powered customer support chatbot
* Retrieves answers from custom knowledge base
* Fast semantic search with FAISS
* Clean and responsive Streamlit UI
* Response time tracking
* High-priority issues highlighted
* Lightweight and easy to run locally

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Gemini API
* FAISS Vector Database
* Sentence Transformers
* LangChain

---

## 📂 Project Structure

```text id="e0bl5s"
RAG-chatbot/
│── app.py
│── setup.py
│── utils.py
│── customer_support_kb.txt
│── vectorstore/
│── requirements.txt
│── .gitignore
│── README.md
│── .env
```

---

## ⚙️ Installation

```bash id="5afwt8"
git clone <repository-url>
cd RAG-chatbot

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

---

## 🔑 Environment Setup

Create a `.env` file:

```env id="rxkxyc"
GOOGLE_API_KEY=your_api_key_here
```

---

## 🧠 Create Vector Database

```bash id="0cboq9"
python setup.py
```

---

## ▶️ Run Application

```bash id="7k7r9p"
streamlit run app.py
```

---

## 💬 Example Queries

* I was charged twice
* Refund not received
* Fraud transaction happened
* Login issue
* Delivery delayed
* Damaged product received

---

## ⚙️ How It Works

1. User enters a query
2. Relevant data is retrieved from FAISS
3. Context is sent to Gemini API
4. AI generates final response
5. Result displayed in Streamlit

---

## 📈 Future Improvements

* Voice chatbot
* Chat history
* Multi-language support
* Cloud deployment
* Admin dashboard

---

## 👨‍💻 Author

SabariRam D

---

## 📄 License

For educational and portfolio purposes only.
