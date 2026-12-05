# 🤖 ConvoAI – AI-Powered Conversational Chatbot

An intelligent conversational AI chatbot built using **Python, Streamlit, LangChain, and Groq LLM**. It allows users to interact with an AI assistant and maintains conversation history for contextual responses.

## 🚀 Live Demo

**Try the application here:**

[🌐 ConvoAI – Live Demo](https://nxbot59mqca2ekge36ubwv.streamlit.app/)

## ✨ Features

- Interactive chatbot interface using Streamlit
- AI-powered conversational responses
- Conversation history management
- Context-aware responses
- Clear chat functionality
- Secure API key management using environment variables and Streamlit Secrets

## 🛠️ Technologies Used

- Python
- Streamlit
- LangChain
- Groq API
- ChatPromptTemplate
- MessagesPlaceholder
- Large Language Models (LLMs)

## ⚙️ Project Architecture

1. User enters a message.
2. ChatPromptTemplate creates the prompt.
3. MessagesPlaceholder manages conversation history.
4. LangChain sends the prompt to the Groq LLM.
5. The model generates an AI response.
6. Streamlit displays the response.

## 📂 Project Structure

```text
ConvoAI/
│
├── app.py
├── convoai_chatbot.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

## 💻 Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/nidigallusandeep-arch/ConvoAI-AI-Powered-Conversational-Chatbot-using-LangChain-and-Groq-LLM.git
```

**2. Navigate to the project**

```bash
cd ConvoAI-AI-Powered-Conversational-Chatbot-using-LangChain-and-Groq-LLM
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure API Key**

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

**5. Run the application**

```bash
streamlit run app.py
```

## 🔐 Security

- API keys are stored in environment variables.
- `.env` is excluded using `.gitignore`.
- Streamlit Cloud Secrets are used for deployment.

## 👨‍💻 Author

**Sandeep Nidigallu**

- GitHub: [nidagallusandeep-arch](https://github.com/nidigallusandeep-arch)
- LinkedIn: [Sandeep Nidigallu](https://linkedin.com/in/sandeepnidigallu)

---

⭐ If you find this project useful, consider giving it a star!
