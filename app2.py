import os
import streamlit as st
from dotenv import load_dotenv
from chat import BaseChat
from database import Db
from prompts import generate_prompt

load_dotenv()

st.set_page_config(page_title="RAG App", page_icon="🤖", layout = 'centered')
st.title("🤖 RAG App")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat" not in st.session_state:
    st.session_state.chat = BaseChat()

llm_model = os.getenv("LLM_MODEL")
if not llm_model:
    st.warning("LLM_MODEL no está configurado en las variables de entorno.")
    llm_model = "gemma3:1b"  # Valor por defecto

# INTERFAZ DEL CHAT__________________________________________________________

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Escribe tu mensaje aquí...")


if user_input:
    if user_input.lower() in ["exit", "salir"]:
        st.session_state.messages.append({"role": "system", "content": "La conversación ha sido terminada por el usuario."})
        st.exit()
    else:
        st.session_state.messages.append({"role": "user", "content": user_input})
        st.chat_message("user").markdown(user_input)

        # consulta DB:
        if "db" not in st.session_state:
            st.session_state.db = Db(collection_name="test_collection")
        relevant_docs = st.session_state.db.query_docs(texts=[user_input], n_results=1)
        texts = relevant_docs['documents'][0] if 'documents' in relevant_docs else []
        for doc in texts:
            st.write(f"\n\n📄 Documento relevante: {doc}")
        # Generar respuesta:
        prompt = generate_prompt.format(relevant_docs=texts, user_input=user_input)
        response = st.session_state.chat.generate_response([{"role": "user", "content": prompt}], llm_model=llm_model)
        st.write(f"\n\n📄 Prompt sended: {prompt}")
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.chat_message("assistant").markdown(response)