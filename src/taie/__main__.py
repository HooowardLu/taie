import streamlit as st
from taie.agent import yuchang

# -------------------------- 页面配置（优化版） --------------------------
st.set_page_config(
    page_title="TaiE Dojo",
    page_icon="🗡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------- 自定义样式（核心优化） --------------------------
st.markdown("""
<style>
/* 全局背景与字体 */
.stApp {
    background-color: #f8f9fa;
}
/* 标题居中美化 */
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 700;
    color: #2c3e50;
    margin-bottom: 5px;
}
.sub-title {
    text-align: center;
    font-size: 16px;
    color: #7f8c8d;
    margin-bottom: 20px;
}
/* 聊天框气泡样式 */
.stChatMessage [data-testid="chatAvatar-user"] {
    background-color: #3498db !important;
}
.stChatMessage [data-testid="chatAvatar-assistant"] {
    background-color: #2ecc71 !important;
}
/* 聊天输入框固定底部 */
.stChatInputContainer {
    position: fixed;
    bottom: 0;
    background: white;
    padding: 15px;
    z-index: 999;
    border-top: 1px solid #eee;
}
/* 侧边栏样式 */
.css-1v3fvcr {
    background-color: #f1f3f5;
}
</style>
""", unsafe_allow_html=True)

# -------------------------- 标题区域 --------------------------
st.markdown('<div class="main-title">TaiE Dojo</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Intelligent Assistant | Powered by Hulk.Lu</div>', unsafe_allow_html=True)
st.divider()

# -------------------------- 会话历史初始化 --------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------- 侧边栏 --------------------------
with st.sidebar:
    st.title("⚙️ Control")
    st.divider()
    
    user_id = st.text_input("🆔 User ID", value="1")
    st.info(f"当前会话 ID：{user_id}")
    
    st.divider()
    if st.button("🗑️ Clear history session", use_container_width=True, type="primary"):
        st.session_state.history = []
        st.rerun()  # 立即刷新页面

# -------------------------- 渲染聊天历史 --------------------------
for msg in st.session_state.history:
    with st.chat_message(name=msg["role"]):
        st.markdown(msg["content"])

# -------------------------- AI 代理初始化 --------------------------
agent = yuchang.Yuchang().get_entity()

# -------------------------- 聊天输入 --------------------------
query = st.chat_input("💬 Ask...")
if query:
    # 显示用户消息
    with st.chat_message("user"):
        st.markdown(query)
    
    # 显示 AI 回复
    with st.chat_message("assistant"):
        state = {"messages": [("user", query)]}
        config = {"configurable": {"thread_id": user_id}}
        
        with st.spinner("思考中..."):
            response = agent.invoke(input=state, config=config)
            content = response["messages"][-1].content
        
        # 流畅打字效果
        msg_placeholder = st.empty()
        typed_text = ""
        for char in content:
            typed_text += char
            msg_placeholder.markdown(typed_text + "▌")
        msg_placeholder.markdown(typed_text)

    # 保存历史
    st.session_state.history.append({"role": "user", "content": query})
    st.session_state.history.append({"role": "assistant", "content": content})

    # 限制历史长度
    if len(st.session_state.history) > 10:
        st.session_state.history = st.session_state.history[-10:]