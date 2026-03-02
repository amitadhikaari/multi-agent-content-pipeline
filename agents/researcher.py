from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(model="llama3")

def researcher(topic):
    prompt = ChatPromptTemplate.from_template(
        "You are a Research Agent. Provide 5 concise research bullet points about {topic}."
    )
    chain = prompt | llm
    return chain.invoke({"topic": topic}).content