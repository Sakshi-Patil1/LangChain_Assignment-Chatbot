# AI Chatbot with Web Search and Memory

A simple AI chatbot built using LangChain, Google Gemini 2.5 Flash, and DuckDuckGo Search. The chatbot can remember previous conversations, perform web searches when needed, and save chat history for future sessions.

## Features

* AI-powered chatbot using Gemini 2.5 Flash
* Real-time web search using DuckDuckGo
* Conversation memory using JSON
* Streaming responses
* Environment variable support using `.env`
* Automatic loading and saving of chat history

## Project Structure

```text
project/
│
├── chatbot.py
├── .env
├── chat_history.json
└── README.md
```

## Installation

### Install Required Libraries

```bash
pip install langchain
pip install langchain-google-genai
pip install langchain-community
pip install python-dotenv
pip install duckduckgo-search
```

### Create a `.env` File

Create a file named `.env` and add:

```env
GOOGLE_API_KEY=your_api_key_here
```

## Run the Chatbot

```bash
python chatbot.py
```

## How It Works

1. Loads previous chat history from `chat_history.json`.
2. Accepts user input from the user.
3. Uses Gemini 2.5 Flash to generate responses.
4. Performs web searches when real-time information is needed.
5. Saves conversation history before exiting.

## Example Queries

* What is the weather today?
* Latest cricket score
* Tell me the latest AI news
* Explain machine learning
* Tell me a joke

## Technologies Used

* Python
* LangChain
* Google Gemini 2.5 Flash
* DuckDuckGo Search
* Python Dotenv


## Author

Sakshi Patil
