import streamlit as st
import pandas as pd
import random

# --- 1. 模拟香港政府数据接口 ---
def get_mock_gov_data(location):
    database = [
        {"name": "海港城 P3", "district": "尖沙咀", "slots": random.randint(0, 50), "fee": 35},
        {"name": "仁安大厦", "district": "旺角", "slots": random.randint(0, 5), "fee": 28},
        {"name": "IFC 二期", "district": "中环", "slots": random.randint(10, 100), "fee": 50}
    ]
    return [p for p in database if location in p['district'] or location in p['name']]

# --- 2. 核心 UI 界面 ---
st.set_page_config(page_title="HK Driver PM Dashboard", layout="wide")
st.title("🚗 HK Driver AI Assistant - 自动化评测看板")

# 侧边栏：模拟版本切换
st.sidebar.header("版本控制")
version = st.sidebar.selectbox("选择迭代版本", ["V1 (Base)", "V2 (RAG+Tool)", "V3 (Geo-Reasoning)"])

# 主界面：核心指标
col1, col2, col3 = st.columns(3)
if version == "V1 (Base)":
    col1.metric("平均评分", "1.2", "-")
    col2.metric("API 成功率", "0%", "-")
    col3.metric("Coffee 识别率", "5%", "-")
elif version == "V2 (RAG+Tool)":
    col1.metric("平均评分", "3.8", "+2.6")
    col2.metric("API 成功率", "95%", "+95%")
    col3.metric("Coffee 识别率", "85%", "+80%")
else:
    col1.metric("平均评分", "4.9", "+1.1")
    col2.metric("API 成功率", "99%", "+4%")
    col3.metric("Coffee 识别率", "98%", "+13%")

# 实时场景测试
st.subheader("🔍 实时场景模拟 (Live Evaluation)")
user_input = st.text_input("测试输入 (例如：旺角边度停车唔惊被 Coffee？)", "旺角")

if st.button("开始跑测"):
    data = get_mock_gov_data(user_input)
    
    if version == "V1 (Base)":
        answer = "旺角有很多停车场，你可以去现场看看。"
        score, reason = 1, "未调用 API，且回答无实质帮助。"
    elif version == "V2 (RAG+Tool)":
        answer = f"查询到{data[0]['name']}剩余{data[0]['slots']}个位。请注意 Coffee 风险。"
        score, reason = 4, "调用了实时数据，理解了本地黑话，但缺乏地理引导。"
    else:
        answer = f"【避坑指南】目前广华街执法频繁。建议前往{data[0]['name']}（余位:{data[0]['slots']}），但注意入口在单行道另一侧。"
        score, reason = 5, "完美！结合了实时性、本地语境与地理空间推理。"

    st.info(f"**助手回答：** {answer}")
    st.success(f"**裁判评分：** {score}/5 \n\n **理由：** {reason}")

# 趋势表
st.subheader("📈 质量演进趋势")
trend_data = pd.DataFrame({
    "迭代轮次": ["V1", "V2", "V3"],
    "得分": [1.2, 3.8, 4.9]
}).set_index("迭代轮次")
st.line_chart(trend_data)