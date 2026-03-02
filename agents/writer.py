from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(model="llama3")

def writer(research_data):
    prompt = ChatPromptTemplate.from_template(
        "You are a Writer Agent. Write a 300-word blog using this research:\n{research_data}"
    )
    chain = prompt | llm
    return chain.invoke({"research_data": research_data}).content