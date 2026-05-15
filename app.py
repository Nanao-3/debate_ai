import streamlit as st
import ollama

from fallacy_detector import detect_fallacies
from scorer import calculate_scores
from voice import listen_to_user, speak_text

st.title("AI Debate Partner")

# TEXT INPUT
user_input = st.text_area("Enter your argument:")

# VOICE INPUT BUTTON
if st.button("🎤 Speak"):

    spoken_text = listen_to_user()

    if spoken_text:
        user_input = spoken_text
        st.success(f"You said: {spoken_text}")
    else:
        st.error("Could not recognize speech.")

# DEBATE BUTTON
if st.button("Debate"):

    # Detect fallacies
    fallacies = detect_fallacies(user_input)

    # Calculate scores
    scores = calculate_scores(user_input)

    # AI Prompt
    prompt = f"""
    You are an AI debate partner.

    Counter the following argument logically and politely:

    {user_input}
    """

    response = ollama.chat(
        model='mistral',
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    ai_response = response['message']['content']

    # Fallacies
    st.subheader("Detected Fallacies")

    if fallacies:
        for fallacy in fallacies:
            st.warning(fallacy)
    else:
        st.success("No obvious fallacies detected.")

    # Scores
    st.subheader("Debate Scores")

    for key, value in scores.items():
        st.progress(value / 10)
        st.write(f"{key}: {value}/10")

    # AI Response
    st.subheader("AI Counterargument")
    st.write(ai_response)

    # Speak AI response
    speak_text(ai_response)