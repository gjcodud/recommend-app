import streamlit as st
import requests

st.title("전공 과목 추천 앱")

grade = st.selectbox(
    "학년",
    ["1학년", "2학년", "3학년", "4학년"]
)

interest = st.selectbox(
    "관심 분야",
    ["AI", "디자인", "웹"]
)

level = st.selectbox(
    "코딩 실력",
    ["초급", "중급"]
)

if st.button("추천받기"):

    response = requests.post(
        "http://backend:8000/recommend",
        json={
            "grade": grade,
            "interest": interest,
            "level": level
        }
    )

    result = response.json()

    st.write("추천 과목")

    for subject in result["recommendation"]:
        st.success(subject)