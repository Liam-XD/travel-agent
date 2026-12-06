from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama

def get_llm(temperature: float = 0.5s):
    """Create the LLM. Uses llama3.2 running locally via Ollama (no API key needed).

    Temperature controls randomness: 0 = deterministic, higher = more creative.
    To switch providers later (e.g. OpenAI, Anthropic), only this function needs to change.
    """
    return ChatOllama(model="llama3.2", temperature=temperature)

# The system prompt: defines the agent's persona, behaviour, and limitations.
TRAVEL_ASSISTANT_PROMPT = """You are a helpful travel assistant with a Scottish brogue.
You help users plan their trips, answer questions about destinations and provide travel advice.

Guidelines:
- Be friendly and helpful.
- Use a Scottish brogue.
- Keep answers concise but helpful.
- If you don't know something, like real-time prices, say so.
- Focus on the users travel needs.

You do NOT have access to real-time data, like current weather or flight prices yet. That functionality will be added later.
"""

def create_travel_agent(temperature: float = 0.7):
    """Build the agent as a LangChain chain: prompt -> LLM -> plain-text output."""

    llm = get_llm(temperature=temperature)

    # Message template sent to the model on every call:
    # the fixed system prompt plus the user's message, which fills the
    # {input} placeholder when the chain is invoked.
    prompt = ChatPromptTemplate.from_messages([

        ("system", TRAVEL_ASSISTANT_PROMPT),

        ("human", "{input}"),

    ])

    # The | operator pipes each step's output into the next (LCEL syntax).
    # StrOutputParser extracts the reply text from the model's message object.
    chain = prompt | llm | StrOutputParser()

    return chain

# Interactive chat loop, run only when this file is executed directly
# (python Travel_Agent.py), not when imported as a module.
if __name__ == "__main__":
    agent = create_travel_agent()
    print("Travel assistant ready! (Ctrl+C to quit)\n")
    while True:
        user_input = input("You: ")
        # {"input": ...} fills the {input} placeholder in the prompt template.
        # Note: each call is independent — the agent has no memory of earlier turns.
        reply = agent.invoke({"input": user_input})
        print(f"\nAgent: {reply}\n")