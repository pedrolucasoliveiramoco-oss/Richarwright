import streamlit as st
from openai import OpenAI

# Initialize OpenAI
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

st.title("Richard Wright Quiz")
st.write("Test your knowledge about Richard Wright!")

# Text content to quiz the user on
content = """
Richard Wright (1908-1960) was a writer who exposed structural racism. 
Born in Natchez, Mississippi, he worked for the WPA in Chicago 
and later lived in exile in Paris. His major works include Native Son and Black Boy.
"""

def generate_quiz():
    prompt = f"Create 3 multiple choice questions based on this text: {content}. Provide the answer key."
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

if st.button("Generate/Refresh Quiz"):
    quiz = generate_quiz()
    st.write(quiz)