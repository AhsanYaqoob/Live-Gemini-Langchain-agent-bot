import os
from dotenv import load_dotenv
from langchain.agents import initialize_agent, Tool
from langchain.memory import ConversationBufferMemory
from langchain_google_genai import ChatGoogleGenerativeAI
from tools.google_search_tool import google_search
from langchain.agents import AgentExecutor

# ========= Load environment variables =========
load_dotenv()
GEMINI_KEY = os.getenv("GEMINI_API_KEY")
GOOGLE_KEY = os.getenv("GOOGLE_API_KEY")
CSE_ID = os.getenv("GOOGLE_CSE_ID")

# ========= Check keys =========
if not (GEMINI_KEY and GOOGLE_KEY and CSE_ID):
    raise ValueError(
        "Missing one of the required environment variables: "
        "GEMINI_API_KEY, GOOGLE_API_KEY, GOOGLE_CSE_ID"
    )

# ========= Initialize Gemini model =========
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GEMINI_KEY,
    temperature=0.7,
    instructions="Always use the Google Search tool to verify or get up‑to‑date information "
        "for questions about events, sports, or current affairs. "
        "Do not rely solely on prior knowledge."
)

# ========= Define Tools =========
tools = [
    Tool(
        name="Google Search",
        func=google_search,
        description=(
            "Use this whenever a question relates to live, current, or recent real‑world "
            "events (sports results, news, weather, current leaders, etc.). "
            "Always prefer searching rather than guessing."
        ),
    )
]

# ========= Memory =========
memory = ConversationBufferMemory(memory_key="chat_history")

# ========= Assemble Agent =========
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent_type="conversation-react-description",
    memory=memory,
    verbose=True,
    handle_parsing_errors=True
)

# ========= Command‑line chat loop =========
print("\n🤖  Live Gemini Bot (LangChain Agent)")
print("Type 'exit' or 'quit' to end conversation.\n")

while True:
    user_input = input("You: ").strip()
    if user_input.lower() in {"exit", "quit"}:
        print("Bot: Goodbye 👋")
        break
    try:
        response = agent.run(user_input)
        print(f"\nBot: {response}\n")
    except Exception as e:
        print(f"[Error] {e}\n")