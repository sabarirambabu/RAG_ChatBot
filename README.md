💬 Customer Support RAG Chatbot
A lightweight Retrieval-Augmented Generation (RAG) chatbot built using Streamlit Streamlit, Google Gemini API, and FAISS Vector Database.
This chatbot answers customer support queries using a custom Knowledge Base by retrieving relevant information and generating accurate responses.

🚀 Features
	•	🔍 Semantic Search using Vector Database
	•	🤖 AI Responses using Google Gemini
	•	⚡ Fast and Lightweight UI
	•	⏱ Response Time Display
	•	🔴 Highlights High Priority Issues
	•	📚 Uses Custom Customer Support KB
	•	🧠 RAG Architecture
	•	💻 Easy to Run Locally

🛠️ Tech Stack
Technology
Purpose
Python
Backend
Streamlit Streamlit
Web Interface
Google Gemini API
Response Generation
FAISS
Vector Database
Sentence Transformers
Embeddings
LangChain
Chunking & Retrieval

📂 Project Structure
RAG-chatbot/
│── app.py
│── setup.py
│── utils.py
│── data/customer_support_kb.txt
│── vectorstore/
│── .env
│── README.md

⚙️ Installation
1️⃣ Clone Repository
git clone <your-repo-link>
cd RAG-chatbot
2️⃣ Create Virtual Environment
python -m venv venv
source venv/bin/activate
3️⃣ Install Dependencies
pip install -r requirements.txt

🔑 Environment Setup
Create .env file:
GOOGLE_API_KEY=your_api_key_here
Get API key from Google Google AI Studio.

🧠 Build Vector Database
Run:
python setup.py
This will:
	•	Load knowledge base
	•	Chunk text
	•	Generate embeddings
	•	Store vectors in FAISS

▶️ Run Application
streamlit run app.py

💬 Example Queries
	•	I was charged twice
	•	Refund not received
	•	Login failed
	•	Fraud transaction happened
	•	My order is delayed
	•	Damaged product received

🔴 Priority Logic
If the retrieved issue has High Priority, chatbot response is highlighted in red.
Examples:
	•	Fraud / Unauthorized Transaction
	•	Double Charge / Multiple Payments

🧩 How It Works
	1	User enters question
	2	Query converted into embeddings
	3	Similar chunks retrieved from FAISS
	4	Relevant context sent to Google Gemini
	5	Final response shown in UI

📈 Future Enhancements
	•	🎤 Voice Input / Output
	•	🌐 Multi-language Support
	•	📊 Admin Dashboard
	•	📝 Chat History
	•	☁️ Cloud Deployment
	•	📱 Mobile Responsive UI

👨‍💻 Author
SabariRam D

📄 License
This project is for educational and portfolio purposes.
