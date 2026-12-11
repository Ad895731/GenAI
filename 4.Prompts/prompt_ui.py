from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import load_prompt
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", vertexai=False)

st.header("Research Tool")
paper_input = st.selectbox(
    "Select Research Paper",
    [
        "Attention Is All You Need",
        "BERT: Pre-training of Deep Bidirectional Transformers",
        "GPT-3: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis",
    ],
)
style_input = st.selectbox(
    "Select Explanation Style",
    ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"],
)
length_input = st.selectbox(
    "Select Explanation Length",
    ["Short (1–2 paragraphs)", "Medium (3–5 paragraphs)", "Long (detailed)"],
)

# Generator ne jo template save kiya tha, usko yahan load karo.
template = load_prompt(Path(__file__).with_name("template.json"))

if st.button("Summarize"):
    # Pipe pehle inputs se prompt banata hai, phir usse Gemini ko bhejta hai.
    chain = template | model
    result = chain.invoke(
        {
            "paper_input": paper_input,
            "style_input": style_input,
            "length_input": length_input,
        }
    )
    st.write(result.text)
