import os
import streamlit as st
import json
from  datetime import datetime


def save_chat_info():
    chat_pre = {
        "name": st.session_state.name,
        "nature": st.session_state.nature,
        "messages": st.session_state.messages,
        "now_version": st.session_state.now_version

    }
    if not os.path.exists("session"):
        os.mkdir("session")
    with open(f"session/{st.session_state.now_version}.json", "w", encoding="utf-8") as f:
        json.dump(chat_pre, f, ensure_ascii=False, indent=2)

def load_history(session_name):
    with open(f"session/{session_name}.json", "r", encoding="utf-8") as f:
        chat_pre = json.load(f)
    st.session_state.name = chat_pre["name"]
    st.session_state.nature = chat_pre["nature"]
    st.session_state.messages = chat_pre["messages"]
    st.session_state.now_version = chat_pre["now_version"]

def load_chat_info():
    session_list = []
    if os.path.exists("session"):
        for file in os.listdir("session"):
            if file.endswith(".json"):
                session_list.append(file.replace(".json", ""))
    session_list.sort(reverse=True)
    return session_list


def load_css():
    css_path = os.path.join(os.path.dirname(__file__), "../css/sidebar.css")
    with open(css_path, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def delete_session(session_list_name):
    try:
        if os.path.exists(f"session/{session_list_name}.json"):
            os.remove(f"session/{session_list_name}.json")
            if session_list_name==st.session_state.now_version:
                st.session_state.messages = []
                st.session_state.now_version = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
                st.rerun()
    except  Exception:
        print("文件删除失败！")
