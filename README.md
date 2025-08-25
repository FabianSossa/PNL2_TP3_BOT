# Chatbot Multi-Agente con Streamlit + LangChain + Groq

Este proyecto implementa un sistema **multi-agente** para consultar **CVs en PDF** con una interfaz web en **Streamlit**.

## 🚀 Ejecución

1. Crear entorno virtual e instalar dependencias:
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

2. Definir tu clave de **Groq**:
```bash
export GROQ_API_KEY="tu_api_key"
```

3. Ejecutar la aplicación:
```bash
streamlit run app_streamlit.py
```

Abrirá la app en [http://localhost:8501](http://localhost:8501).

## 📂 Estructura
```
.
├── app_streamlit.py      # Código principal de la app
├── data/
│   ├── roster.yaml       # Configuración de agentes y CVs
│   └── cvs/              # CVs en PDF
├── requirements.txt
└── README.md
```

## 🧑‍💻 Uso
- Si no mencionas ningún nombre → responde el **Agente Alumno** (default).
- Si mencionas un nombre → responde el agente correspondiente.
- Si mencionas varios → responde cada agente por separado.

![Demo del chatbot](Captura_bot.png)