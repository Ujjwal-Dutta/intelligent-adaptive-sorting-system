import streamlit as st
import pandas as pd
import numpy as np
import os
import time

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

import matplotlib.pyplot as plt

st.set_page_config(page_title="Adaptive Sorting System")

st.title("🧠 Intelligent Adaptive Sorting System")

# Create CSV if missing

if not os.path.exists("results.csv"):
    df = pd.DataFrame(columns=[
        "object_type",
        "reaction_time",
        "correct",
        "difficulty"
    ])
    df.to_csv("results.csv", index=False)

# Sorting Simulation

st.header("🎮 Sorting Simulation")

object_types = ["Fruit", "Shape", "Animal"]
difficulty_levels = ["Easy", "Medium", "Hard"]

selected_object = st.selectbox(
    "Select Object Type",
    object_types
)

difficulty = st.selectbox(
    "Difficulty Level",
    difficulty_levels
)

# Timer Handling

if "start_time" not in st.session_state:
    st.session_state.start_time = None

if "reaction_time" not in st.session_state:
    st.session_state.reaction_time = None

# Start Button

if st.button("Start Sorting"):
    st.session_state.start_time = time.time()
    st.success("Sorting Started!")

# Finish Button

if st.button("Finish Sorting"):

    if st.session_state.start_time is None:
        st.warning("Click Start Sorting first!")

    else:
        st.session_state.reaction_time = round(
            time.time() - st.session_state.start_time,
            2
        )

        st.success(
            f"Reaction Time: {st.session_state.reaction_time} sec"
        )

# Correct Selection

correct = st.radio(
    "Was sorting correct?",
    [1, 0]
)

# Save Button (Now Always Visible)

if st.button("Save Result"):

    if st.session_state.reaction_time is None:
        st.warning("Finish sorting first!")

    else:

        new_data = pd.DataFrame([[
            selected_object,
            st.session_state.reaction_time,
            correct,
            difficulty
        ]], columns=[
            "object_type",
            "reaction_time",
            "correct",
            "difficulty"
        ])

        data = pd.read_csv("results.csv")

        data = pd.concat(
            [data, new_data],
            ignore_index=True
        )

        data.to_csv(
            "results.csv",
            index=False
        )

        st.success("Result Saved Successfully!")

        st.session_state.start_time = None
        st.session_state.reaction_time = None

# Load Data

data = pd.read_csv("results.csv")

# Activate AI

if len(data) >= 6:

    st.header("🤖 AI Learning System")

    encoded_data = data.copy()

    label_encoders = {}

    for col in ["object_type", "difficulty"]:
        le = LabelEncoder()
        encoded_data[col] = le.fit_transform(encoded_data[col])
        label_encoders[col] = le

    X = encoded_data[[
        "object_type",
        "reaction_time",
        "difficulty"
    ]]

    y = encoded_data["correct"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = RandomForestClassifier()

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(
        y_test,
        y_pred
    )

    st.success(
        f"🎯 Model Accuracy: {accuracy:.2f}"
    )

    # Adaptive Difficulty

    avg_time = data["reaction_time"].mean()

    if avg_time < 2:
        suggested = "Hard"
    elif avg_time < 3:
        suggested = "Medium"
    else:
        suggested = "Easy"

    st.info(
        f"⚙ Suggested Next Level: {suggested}"
    )

    # Training Recommendation

    accuracy_rate = data["correct"].mean()

    if accuracy_rate > 0.8:
        msg = "Advanced Training Recommended"
    elif accuracy_rate > 0.5:
        msg = "Intermediate Training Recommended"
    else:
        msg = "Beginner Training Recommended"

    st.warning(f"🧠 {msg}")

    # Graphs

    st.subheader("📊 Reaction Time Distribution")

    fig, ax = plt.subplots()
    ax.hist(data["reaction_time"], bins=10)
    st.pyplot(fig)

    st.subheader("📈 Correct vs Incorrect")

    counts = data["correct"].value_counts()

    fig2, ax2 = plt.subplots()
    ax2.bar(
        ["Incorrect", "Correct"],
        [
            counts.get(0, 0),
            counts.get(1, 0)
        ]
    )

    st.pyplot(fig2)

else:

    st.warning(
        "⚠ Add at least 6 records to activate AI system"
    )