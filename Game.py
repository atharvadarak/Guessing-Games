import streamlit as st
import random

st.title("🎯 Number Guessing Game")

# Initialize the secret number in session state
if "secret" not in st.session_state:
    st.session_state.secret = random.randint(1, 100)

guess = st.number_input("Enter your guess (1–100):", min_value=1, max_value=100, step=1)

if st.button("Guess"):
    secret = st.session_state.secret

    if guess < secret:
        st.warning("Too low! Try again.")
    elif guess > secret:
        st.warning("Too high! Try again.")
    else:
        st.success("🎉 Correct! You guessed the number!")
        if st.button("Play again"):
            st.session_state.secret = random.randint(1, 100)
            st.experimental_rerun()
