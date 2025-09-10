import streamlit as st
import random

st.title("🥂 Wedding Snack Checker")

# Ask if they’re bringing a fruit date
bring_date = st.radio(
    "Are you bringing a date (the fruit) to the wedding?",
    ("Select an option", "Yes", "No")
)

# Funny/sarcastic responses
yes_responses = [
    "Wow, nothing says ‘party time’ like dried fruit in your pocket.",
    "Perfect, everyone was worried there wouldn’t be enough natural sugar at the open bar.",
    "Great idea — just don’t let anyone mistake it for a fancy appetizer."
]

no_responses = [
    "So you’re just going to show up fruitless? Bold move.",
    "Don’t worry, someone’s grandma probably smuggled in prunes anyway.",
    "Good. Less chance of people thinking you’re on a weird cleanse."
]

# Show sarcasm only after they pick Yes or No
if bring_date == "Yes":
    st.write(random.choice(yes_responses))
elif bring_date == "No":
    st.write(random.choice(no_responses))