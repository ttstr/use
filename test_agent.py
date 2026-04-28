import os
from openai import OpenAI
import streamlit as st
from  datetime import datetime
import json
from load_fun_set import *
print("代码开头")
load_css()
#先初始化形成session_state中的键值对
if "now_version" not in st.session_state:
    st.session_state.now_version = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
if "messages" not in st.session_state:
    st.session_state.messages = []
st.set_page_config(
    page_title="光之霸王主宰者",
    page_icon="🧑‍🚀",
    layout="centered",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://aistudio.baidu.com/overview',
        'About': "这是我们的团队作品"
    }
)

st.title("光之霸王主宰者")
st.write("智慧校园AI原生--基于金蝶苍穹的新质校园智能体创新平台")

st.logo(image="./img/粉色毛茸茸微信图标_爱给网_aigei_com.png")

with st.sidebar:#侧边栏修饰
    st.subheader("历史会话")
    
    # 点击新建会话按钮时保存并清空
    if st.button("新建会话", icon="🧑‍🚀", width="stretch", type="primary"):
        if st.session_state.messages:  # 只有有消息时才保存
            save_chat_info()
            st.session_state.messages = []
            st.session_state.now_version = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
            st.rerun()


    st.text("历史会话")
    session_list=load_chat_info()
    if not session_list:
        st.caption("暂无历史会话")
    else:
        for history in session_list:
            col1, col2 = st.columns([4, 1])
            with col1:
                if st.button(history,  icon="🔊",width="stretch", key=f"history_{history}",type="primary" if history==st.session_state.now_version else "secondary"):
                    load_history(history)
                    st.rerun()


            with col2:
                if st.button("❌", width="stretch", type="secondary", key=f"delete_{history}"):
                    delete_session(history)
    name = st.text_input("", placeholder="请输入你的AI名字")
    nature = st.text_area("", placeholder="请输入你的AI性格")
    
    # 更新 session_state
    st.session_state.name = name
    st.session_state.nature = nature

# 显示历史消息
st.text(st.session_state.now_version)
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

print("st缓冲区初始化")

role_define="""
           你叫%s,性格：%s
           你的回答遵循如下规则：
           1.你的回答比较简短
           2.你的回答类似与微信聊天那样，比较让人有参与感和能感受到交互性
           3.你很难生气"""


prompt = st.chat_input("请输入你的问题")
if prompt:
    st.chat_message("user").write(prompt)
    st.session_state.messages.append({"role":"user","content":prompt})#记忆化设置
    print("输入提示词后")
    
    client = OpenAI(
        api_key=os.environ.get('DEEPSEEK_API_KEY'),
        base_url="https://api.deepseek.com"
    )

    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[
            {
                "role": "system",
                "content": role_define % (st.session_state.name, st.session_state.nature),
            },
            *st.session_state.messages
        ],
        stream=True,
        extra_body={
            "thinking": {"type": "enabled"}
        },
        max_tokens=1024
    )
    
    content = ""
    print("开始流式输出")
    
    with st.chat_message("assistant"):
        response_ret = st.empty()
        for chunk in response:
            if chunk.choices[0].delta.content is not None:
                content += chunk.choices[0].delta.content
                response_ret.markdown(content)

    st.session_state.messages.append({"role":"assistant","content":content})#记忆化设置
    save_chat_info()



