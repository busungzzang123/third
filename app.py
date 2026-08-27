import streamlit as st
import pandas as pd
import re

st.title("월급 계산기")

uploaded_file = st.file_uploader("엑셀 파일을 업로드하세요", type=["xlsx"])

wage = st.number_input("시급을 입력하세요", min_value=0)

total_hours = 0.0
holiday_pay = 0.0

if uploaded_file:
    df = pd.read_excel(uploaded_file)
    st.write(df)

    # "합계" 행은 계산에서 제외하고 실제 근무일자만 추출
    work_df = df[df["날짜(요일)"] != "합계"].copy()

    # "2026-08-07(금)" -> "2026-08-07" 만 추출해서 날짜형으로 변환
    work_df["날짜"] = work_df["날짜(요일)"].str.extract(r"(\d{4}-\d{2}-\d{2})")
    work_df["날짜"] = pd.to_datetime(work_df["날짜"])

    # ISO 기준 주차로 그룹핑
    work_df["주차"] = work_df["날짜"].dt.isocalendar().week

    total_hours = work_df["총 근무시간"].sum()

    for week, group in work_df.groupby("주차"):
        week_hours = group["총 근무시간"].sum()
        if week_hours >= 15:
            holiday_pay += wage * (week_hours / 40) * 8

monthly_pay = wage * total_hours
total_pay = monthly_pay + holiday_pay

# 3.3% 원천징수 세금 공제
tax = total_pay * 0.033
net_pay = total_pay - tax

st.write(f"총 근무시간: {total_hours:.2f}시간")
st.write(f"월급: {monthly_pay:,.0f}원")
st.write(f"주휴수당: {holiday_pay:,.0f}원")
st.write(f"총 지급액: {total_pay:,.0f}원")
st.write(f"세금(3.3%): -{tax:,.0f}원")
st.write(f"**실수령액: {net_pay:,.0f}원**")