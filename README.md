# 🚀 Multi-Agent Content Pipeline (Local LLM Based)

A modular Multi-Agent AI system that generates blog content using a structured agent collaboration architecture powered by a local Large Language Model (LLM).

This project demonstrates how real-world AI systems can be designed beyond single-prompt usage by implementing the Orchestrator/Subagent pattern.

---

## 🧠 Project Overview

Instead of generating content using one large prompt, this system divides the task into multiple specialized AI agents:

- 🔍 Research Agent – Gathers insights about the topic  
- ✍️ Writer Agent – Creates structured blog content  
- 📝 Editor Agent – Improves clarity and grammar  
- 📢 Publisher Agent – Finalizes and formats the content  
- 🧠 Orchestrator – Manages the workflow and agent delegation  

Each agent has a clearly defined responsibility, ensuring modularity and scalability.

---

## 🏗 Architecture
User Input
↓
Orchestrator
↓
Research → Writer → Editor → Publisher
↓
Local LLM (Llama3 via Ollama)


The Orchestrator controls the flow and ensures agents do not directly call each other.

---

## ⚙️ Technologies Used

- Python  
- LangChain  
- Ollama (Local LLM Server)  
- Llama3  
- Virtual Environments  
- Modular Python Package Structure  
- Git  

---

## 📂 Project Structure
multi_agent_content/
│
├── main.py
├── orchestrator.py
└── agents/
├── init.py
├── researcher.py
├── writer.py
├── editor.py
└── publisher.py


---

## 🚀 How to Run the Project

### 1️⃣ Clone the Repository
git clone <repo-link>
cd multi-agent-content


### 2️⃣ Create Virtual Environment
python -m venv venv
source venv/bin/activate # Mac/Linux


### 3️⃣ Install Dependencies

If you have requirements.txt:
pip install -r requirements.txt


If not, install manually:
pip install langchain langchain-ollama ollama


### 4️⃣ Install and Start Ollama

Download Ollama from:
https://ollama.com

Start the server:
ollama serve

Pull the model:
ollama pull llama3


### 5️⃣ Run the Project

Open a new terminal:


source venv/bin/activate
python main.py


Enter a blog topic and watch the multi-agent pipeline execute.

---

## 🎯 Key Concepts Demonstrated

- Multi-Agent Collaboration  
- Orchestrator/Subagent Pattern  
- Modular AI Architecture  
- Clear Role Separation  
- Local Model Serving  
- LLM Integration in Python  
- Structured Task Delegation  

---

## 🧪 Example Execution Flow

1. User enters a blog topic  
2. Orchestrator delegates task to Research Agent  
3. Research Agent gathers topic insights  
4. Writer Agent generates structured draft  
5. Editor Agent refines the content  
6. Publisher Agent formats final output  
7. Final blog content is displayed  

Each agent independently communicates with the LLM.

---

## 🔮 Future Improvements

- Convert CLI system to FastAPI-based API  
- Add structured JSON outputs  
- Implement retry mechanisms  
- Add logging & monitoring  
- Enable async agent execution  
- Dockerize the application  
- Deploy to cloud  

---

## 📌 Why This Project?

This project was built to understand how agentic AI systems are structured in real-world applications rather than relying only on single prompt engineering techniques.

It focuses on:

- System architecture  
- Modular design  
- Agent collaboration  
- Local AI infrastructure  

---

## 📜 License

This project is built for educational and learning purposes.
