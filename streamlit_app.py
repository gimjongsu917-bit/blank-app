import streamlit as st

st.title("🎈 간단한 Streamlit 예시 페이지")
st.write("아래는 Streamlit의 기본 기능 예시입니다.")

# 텍스트 입력
name = st.text_input("이름을 입력하세요:")

# 버튼
if st.button("인사하기"):
    st.success(f"안녕하세요, {name}님!")

# 슬라이더
value = st.slider("숫자를 선택하세요", 0, 100, 50)
st.write(f"선택한 값: {value}")

# 간단한 차트
import numpy as np
import pandas as pd
data = pd.DataFrame({
    'x': np.arange(1, 11),
    'y': np.random.randint(1, 100, 10)
})
st.line_chart(data.set_index('x'))
