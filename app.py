import streamlit as st

st.title("주급 계산기")

wage = st.number_input("시급을 입력하세요")
hours = st.number_input("이번 주 총 근무시간을 입력하세요")

weekly_pay = wage * hours
st.write(f"주급: {weekly_pay:,.0f}원")

if hours >= 15:
    holiday_pay = wage * (hours / 40) * 8
else:
    holiday_pay = 0

st.write(f"주휴수당: {holiday_pay:,.0f}원")

all_pay = weekly_pay + holiday_pay 

st.write(f"총 주급: {all_pay:,.0f}원")