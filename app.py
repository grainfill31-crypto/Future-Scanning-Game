import streamlit as st
import pandas as pd
import random

# 页面配置
st.set_page_config(page_title="Future Scanner Digital", layout="centered")

# 模拟卡片数据库 (你可以之后把你的Excel内容填进去)
if 'cards' not in st.session_state:
    st.session_state.cards = {
        "Economy": ["He Economy (男性经济)", "Space Data Economy"],
        "Technology": ["DeepSeek Moment", "Quantum Computing"],
        "Socio-cultural": ["Extreme Longevity", "Globally Connected"],
        "Governance": ["AI Regulation", "Digital Citizenship"],
        "Environment": ["Green Concrete", "Decarbonisation"],
        "Well-being": ["Healthcare Workers Shortage", "Social Prescriptions"]
    }

# 初始化游戏状态
if 'page' not in st.session_state:
    st.session_state.page = "Home"
    st.session_state.profession = ""
    st.session_state.values = ""
    st.session_state.selected_waves = []

# --- 逻辑函数 ---
def next_page(page_name):
    st.session_state.page = page_name

# --- 页面路由 ---

# 1. 首页
if st.session_state.page == "Home":
    st.title("🚀 Future Scanner: Digital Version")
    st.markdown("### 欢迎来到未来扫描模拟器\n这是一款辅助你探索职业与未来趋势碰撞的游戏。")
    if st.button("进入游戏 / Enter Game"):
        next_page("Init")

# 2. 初始化
elif st.session_state.page == "Init":
    st.title("👤 角色设定")
    st.session_state.profession = st.text_input("你的职业 (如: 电影明星):", placeholder="Movie Star")
    st.session_state.values = st.text_area("你的3个价值观 (如: 赚钱, 成名, 创意):")
    if st.button("开启未来之门"):
        if st.session_state.profession and st.session_state.values:
            next_page("Wave")
        else:
            st.warning("请先填写完整哦！")

# 3. Wave 阶段
elif st.session_state.page == "Wave":
    st.title("🌊 Wave 趋势抽取")
    st.write(f"当前职业：**{st.session_state.profession}**")
    
    # 随机抽卡逻辑
    waves = {k: random.choice(v) for k, v in st.session_state.cards.items()}
    st.session_state.current_waves = waves
    
    for domain, wave in waves.items():
        with st.expander(f"领域: {domain} —— 抽取到: {wave}"):
            st.info(f"💡 **AI 助攻**：作为一名{st.session_state.profession}，这个趋势可能意味着...")
            st.write(f"如果你面临{wave}，你可能需要重新考虑你的资源分配。例如在电影行业，这可能变成一个新的剧本题材。")

    if st.button("进入逻辑碰撞 (Co-occurrence)"):
        next_page("Co-occurrence")

# 4. 逻辑碰撞 (简化版演示)
elif st.session_state.page == "Co-occurrence":
    st.title("🔗 逻辑碰撞")
    st.write("选择两张卡片并输入你的模糊想法，AI 将为你补全逻辑。")
    options = list(st.session_state.current_waves.values())
    w1 = st.selectbox("选择卡片 1", options)
    w2 = st.selectbox("选择卡片 2", options)
    user_idea = st.text_input("你的模糊联想:")
    
    if st.button("AI 脑暴"):
        st.success(f"✨ **AI 场景生成**：在{w1}与{w2}的交织下，{user_idea} 演变成了...")
        st.write("一个全新的商业模式诞生了！这不仅符合你的价值观，还利用了技术红利。")
    
    if st.button("遭遇突发冲击 (Shock)"):
        next_page("Shock")

# 5. Shock & Headline (整合页)
elif st.session_state.page == "Shock":
    st.title("💥 突发冲击 & 结局")
    st.error("🚨 警告：全球 AI 监管法案突然出台，你的行业面临洗牌！")
    st.write("根据你的应对，你的 10 年后新闻头条是：")
    st.header(f"《{st.session_state.profession}转型成功：在动荡中坚守{st.session_state.values.split(',')[0]}》")
    st.image("https://via.placeholder.com/600x400.png?text=Future+News+Cover", caption="AI 生成的头条封面")
    
    if st.button("重新开始"):
        st.session_state.page = "Home"
