import streamlit as st

if 'messages' not in st.session_state:
    st.session_state.messages=[]

st.title("My Chatbot")

with st.sidebar:
    st.header("Setting")
    options=["Upper","Lower","Toggle"]
    mode = st.selectbox("Options",options)
    count=st.slider("Message count",min_value=2,max_value=10,value=6,step=2)

    st.header("Config")
    st.json({
        "mode":mode,
        "count":count
    })

text=st.chat_input("Enter a string")
if text:
    if mode=="Upper":
        result=text.upper()
    elif mode=="Lower":
        result=text.lower()
    elif mode=="Toggle":
        result=text.swapcase()
    else:
        result=text
    st.session_state.messages.append({"role":"user","message":text})
    st.session_state.messages.append({"role":"assistant","message":result})

for item in st.session_state.messages:
    with st.chat_message(item["role"]):
        st.write(item["message"])


