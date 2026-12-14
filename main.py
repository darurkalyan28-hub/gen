
import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="AI Text Generator",
    page_icon="✍️",
    layout="centered"
)

st.title("✍️ AI Text Generator")
st.write("Generate text easily using Artificial Intelligence.")

# Get Groq API key securely
try:
    client = Groq(
        api_key=st.secrets["GROQ_API_KEY"]
    )
except Exception:
    st.error("Groq API key is missing. Please check Streamlit Secrets.")
    st.stop()

# User input
prompt = st.text_area(
    "Enter your topic or prompt:",
    placeholder="Example: Write about Artificial Intelligence"
)

if st.button("✨ Generate Text"):
    if prompt.strip():
        with st.spinner("Generating your text..."):
            try:
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

                result = response.choices[0].message.content

                st.subheader("Generated Text")
                st.write(result)

            except Exception as e:
                st.error(f"Generation failed: {e}")
    else:
        st.warning("Please enter a prompt first.")

