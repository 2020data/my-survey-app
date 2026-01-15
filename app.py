# -*- coding: utf-8 -*-
"""
Created on Thu Jan 15 14:05:05 2026

@author: User
"""
import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd
from datetime import datetime

st.title("問卷系統 (連結 Google Sheets)")

# 建立 Google Sheets 連線
conn = st.connection("gsheets", type=GSheetsConnection)

# 讀取現有資料（用於檢查或顯示）
existing_data = conn.read(worksheet="Sheet1", usecols=[0, 1, 2, 3])
existing_data = existing_data.dropna(how="all")

with st.form("survey_form"):
    age = st.number_input("1. 您的年齡", min_value=1, max_value=100, value=25)
    gender = st.radio("2. 您的性別", ["男", "女", "其他"])
    education = st.selectbox("3. 您的教育程度", ["高中或以下", "學士", "碩士", "博士"])
    
    submit_button = st.form_submit_button("提交問卷")

if submit_button:
    # 準備新資料
    new_data = pd.DataFrame([{
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Age": age,
        "Gender": gender,
        "Education": education
    }])

    # 合併舊資料與新資料
    updated_df = pd.concat([existing_data, new_data], ignore_index=True)

    # 寫回 Google Sheets
    conn.update(worksheet="Sheet1", data=updated_df)
    
    st.success("資料已成功寫入 Google Sheets！")
    st.balloons()