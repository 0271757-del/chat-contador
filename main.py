import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Contador de palabras")
st.title("Chat contador de palabras")

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

system_message = (
    "Eres un contador de palabras. Examina únicamente el mensaje más reciente del usuario. "
    "Devuelve solo las palabras que aparezcan más de una vez, y la cantidad de veces que se dijo. con el formato 'palabra: número'. "
    "Si no hay repeticiones, responde exactamente: 'Ninguna palabra se repite.' "
    "No incluyas explicaciones ni texto adicional."
)

if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({"role": "system", "content": "Escribe lo que quieras y te diré qué palabras se repiten más de una vez"})

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

prompt = st.chat_input("Escribe para contar las palabras repetidas")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        temperature=0,
        messages=[
            {"role": m["role"], "content": m["content"]}
            for m in st.session_state.messages
        ]
    )

    response_message = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": response_message})
    st.chat_message("assistant").write(response_message)
