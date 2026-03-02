from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(model="llama3")

def editor(draft):
    prompt = ChatPromptTemplate.from_template(
        "You are an Editor Agent. Improve grammar and clarity:\n{draft}"
    )
    chain = prompt | llm
    return chain.invoke({"draft": draft}).content