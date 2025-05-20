import streamlit as st
import pandas as pd
from sklearn.ensemble import IsolationForest
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

def generate_answer(prompt):
    model_name = "mistralai/Mistral-7B-Instruct-v0.1"

    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        torch_dtype=torch.float16,
        device_map="auto"
    )

    inputs = tokenizer(prompt, return_tensors="pt").to("cuda")
    outputs = model.generate(**inputs, max_new_tokens=200)
    response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return response

def chatbot(df):
    if df is not None:
        if 'age' in df.columns:
            df['age_group'] = pd.cut(
                df['age'],
                bins=[0, 12, 18, 59, 120],
                labels=['Child', 'Teen', 'Adult', 'Senior']
            )

        model = IsolationForest(contamination=0.05, random_state=42)
        numeric_data = df.select_dtypes(include='number')
        df['anomaly'] = model.fit_predict(numeric_data)
        df['anomaly'] = df['anomaly'].map({1: 'Normal', -1: 'Anomaly'})

        st.title("🧠 Chatbot")
        st.markdown(f"✅ **Dataset shape:** {df.shape[0]} rows × {df.shape[1]} columns")
        st.subheader("📊 Anomalies Detected")
        st.dataframe(df[df['anomaly'] == 'Anomaly'])

        st.subheader("💬 Ask a question about the anomalies:")
        question = st.text_input("Your question (e.g., 'How many anomalies involve children?')")

        if question:
            with st.spinner("🤖 Thinking..."):
                try:
                    # You can also append some context from df here
                    context = df[df['anomaly'] == 'Anomaly'].to_string(index=False)
                    prompt = f"Here is a dataset with some anomalies:\n{context}\n\nQuestion: {question}\nAnswer:"
                    answer = generate_answer(prompt)
                    st.markdown("**Answer:**")
                    st.write(answer)
                except Exception as e:
                    st.error(f"❌ Error: {e}")
    else:
        st.warning("Please upload a CSV file to begin.")
