import re
import pdfplumber
import yaml
import streamlit as st
from groq import Groq
from langchain.prompts import ChatPromptTemplate

# Inicializa Groq (usa tu API Key desde variable de entorno)
import os
client = Groq(os.getenv("GROQ_API_KEY"))

def load_agents(roster_file="data/roster.yaml"):
    with open(roster_file, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def parse_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

class Agent:
    def __init__(self, name, files):
        self.name = name
        self.docs = [parse_pdf(f) for f in files]

    def answer(self, query):
        context = "\n".join(self.docs)
        prompt_template = ChatPromptTemplate.from_template(
            "Responde en base al siguiente CV de {name}:\n{context}\n\nPregunta: {query}"
        )
        prompt = prompt_template.format_messages(
            name=self.name,
            context=context,
            query=query
        )

        response = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=[{"role": "user", "content": prompt[0].content}]
        )
        return response.choices[0].message.content

def conditional_edge(query, agents, default_agent):
    selected = []
    for agent in agents:
        if re.search(agent.name, query, re.IGNORECASE):
            selected.append(agent)
    if not selected:
        return [default_agent]
    return selected

# ---- INTERFAZ STREAMLIT ----
def main():
    st.title("🤖 Chatbot Multi-Agente de CVs (Groq + Streamlit)")

    roster = load_agents("data/roster.yaml")
    agents = [Agent(r["name"], r["files"]) for r in roster]
    default_agent = next(a for a in agents if a.name.lower() == "alumno")

    query = st.text_input("Escribe tu pregunta:")

    if st.button("Consultar"):
        if not query.strip():
            st.warning("Por favor escribe una consulta")
        else:
            selected_agents = conditional_edge(query, agents, default_agent)
            for agent in selected_agents:
                st.subheader(f"📄 Respuesta de {agent.name}")
                answer = agent.answer(query)
                st.write(answer)

if __name__ == "__main__":
    main()
