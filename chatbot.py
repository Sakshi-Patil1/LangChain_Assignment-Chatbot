import os #used to access environment variable
import json #used to store past data

from dotenv import load_dotenv #loads the secrets from .env file
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage #conversation is store in the form of object in langChain ...system msg gives rules to ai
from langchain_community.tools import DuckDuckGoSearchRun #web search using DuckDuckGo search engine....it is a free

load_dotenv() #key comes in the environment

# Search tool - no API key needed
search_tool = DuckDuckGoSearchRun()

# LLM with search tool bound
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", #gives fast response, and low cost compared to other models, normal chatbot sathi puresa
    streaming=True
)
llm_with_tools = llm.bind_tools([search_tool])

# STEP 1: Load old memory
try:
    with open("chat_history.json", "r") as file:
        data = json.load(file)
    print(f"(Memory loaded: {len(data)} past messages)")
except FileNotFoundError:
    data = []
    print("(No past memory. Starting fresh.)")

# STEP 2: Convert JSON → LangChain messages
chat_history = []
for msg in data:
    if msg["role"] == "human":
        chat_history.append(HumanMessage(content=msg["content"]))
    else:
        chat_history.append(AIMessage(content=msg["content"]))

print("Chatbot is ready! Type 'quit' to exit.")
print("-" * 40)

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        print("bye!")

        # Save memory
        json_data = []
        for msg in chat_history:
            if isinstance(msg, HumanMessage):
                json_data.append({"role": "human", "content": msg.content})
            elif isinstance(msg, AIMessage):
                # Only save if content is not empty
                if msg.content:
                    json_data.append({"role": "ai", "content": msg.content})

        with open("chat_history.json", "w") as file:
            json.dump(json_data, file, indent=2)

        print("(Memory saved!)")
        break

    if user_input.strip() == "":
        continue

    chat_history.append(HumanMessage(content=user_input))

    messages = [
        SystemMessage(content=(
            "You are a helpful and friendly AI assistant. "
            "You have access to a web search tool called duckduckgo_search. "
            "Use it whenever the user asks about current events, weather, news, "
            "cricket scores, stock prices, or anything needing real-time information. "
            "Always remember details the user has told you like their name or preferences."
        ))
    ] + chat_history

    # STEP A: Gemini decides - search 
    ai_response = llm_with_tools.invoke(messages)

    # STEP B: Jar search tool call zala
    if ai_response.tool_calls:
        print("Bot: (searching the web...)", flush=True)

        # Every tool call execute karo
        tool_messages = []
        for tool_call in ai_response.tool_calls:
            try:
                result = search_tool.invoke(tool_call["args"])
                tool_messages.append(
                    ToolMessage(
                        content=str(result),
                        tool_call_id=tool_call["id"]
                    )
                )
            except Exception as e:
                tool_messages.append(
                    ToolMessage(
                        content=f"Search failed: {str(e)}",
                        tool_call_id=tool_call["id"]
                    )
                )

        # Search results + original messages pathuन final answer mila
        messages_with_results = messages + [ai_response] + tool_messages

        print("Bot: ", end="", flush=True)
        full_response = ""
        for chunk in llm.stream(messages_with_results):
            print(chunk.content, end="", flush=True)
            full_response += chunk.content

    else:
        # Search nahi lagla - direct streaming
        print("Bot: ", end="", flush=True)
        full_response = ""
        for chunk in llm.stream(messages):
            print(chunk.content, end="", flush=True)
            full_response += chunk.content

    print()
    chat_history.append(AIMessage(content=full_response))
    print("-" * 40)