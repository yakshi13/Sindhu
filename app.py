import streamlit as st
import pandas as pd
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI()

st.title("💬 Chatbot + 📊 CSV Bar Chart Visualizer")

# --- CSV Upload and Graph Section ---
uploaded_file = st.file_uploader("Upload a CSV file", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("### Data Preview", df.head())

    # Allow user to pick X and Y columns
    if len(df.columns) >= 2:
        x_axis = st.selectbox("Select X-axis column", df.columns)
        y_axis = st.selectbox("Select Y-axis column", df.columns)

        # Show graph using Streamlit's bar chart
        if st.button("Show Bar Chart"):
            st.bar_chart(df.set_index(x_axis)[y_axis])

st.divider()

# --- Chatbot Section ---
st.subheader("💬 Ask the Bot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Show chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Type your question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get bot response
    with st.chat_message("assistant"):
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    *st.session_state.messages
                ]
            )
            reply = response.choices[0].message.content
            st.markdown(reply)
        except Exception as e:
            st.error(f"Error: {e}")

    # Save reply
    st.session_state.messages.append({"role": "assistant", "content": reply})
