import re

import pandas as pd
import plotly.express as px
import streamlit as st

from database import authenticate_user, create_user, init_db
from data_utils import load_uci_dataset, make_demo_data


st.set_page_config(
    page_title="Heart Health Dashboard",
    page_icon=":blue_heart:",
    layout="wide",
)


def show_authentication() -> None:
    st.title("Heart Health Dashboard")
    st.write("Create an account or sign in to open the project dashboard.")
    login_tab, signup_tab = st.tabs(["Login", "Sign up"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username", max_chars=30)
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login", type="primary")
        if submitted:
            clean_username = username.strip()
            if not clean_username or not password:
                st.error("Enter both your username and password.")
            elif authenticate_user(clean_username, password):
                st.session_state["authenticated"] = True
                st.session_state["username"] = clean_username
                st.rerun()
            else:
                st.error("Username or password is incorrect.")

    with signup_tab:
        with st.form("signup_form"):
            username = st.text_input("Choose a username", max_chars=30)
            password = st.text_input("Choose a password", type="password")
            confirm_password = st.text_input("Confirm password", type="password")
            submitted = st.form_submit_button("Create account")
        if submitted:
            clean_username = username.strip()
            if not re.fullmatch(r"[A-Za-z0-9_.-]{3,30}", clean_username):
                st.error(
                    "Use 3-30 characters: letters, numbers, dots, "
                    "underscores, or hyphens."
                )
            elif len(password) < 8:
                st.error("Choose a password with at least 8 characters.")
            elif password != confirm_password:
                st.error("The passwords do not match.")
            elif create_user(clean_username, password):
                st.success("Account created. You can now log in.")
            else:
                st.error("That username is already in use.")


def show_overview(data: pd.DataFrame) -> None:
    st.title("Project Dashboard")
    st.caption(
        "This overview uses generated sample records for interface "
        "demonstration. It is not real patient data."
    )

    first, second, third = st.columns(3)
    first.metric("Sample records", len(data))
    second.metric(
        "Group B (demo label)",
        f"{(data['Demo group'] == 'Group B').mean():.1%}",
    )
    third.metric("Average age", f"{data['Age'].mean():.1f} years")

    left, right = st.columns(2)
    with left:
        chart = px.histogram(
            data,
            x="Age",
            color="Demo group",
            barmode="overlay",
            opacity=0.75,
            title="Generated age distribution",
            color_discrete_map={"Group A": "#2F6B7C", "Group B": "#D98959"},
        )
        st.plotly_chart(chart, use_container_width=True)
    with right:
        chart = px.histogram(
            data,
            x="Chest pain",
            color="Demo group",
            barmode="group",
            title="Records by chest-pain category",
            color_discrete_map={"Group A": "#2F6B7C", "Group B": "#D98959"},
        )
        st.plotly_chart(chart, use_container_width=True)

    st.subheader("Sample rows")
    st.dataframe(data.head(10), use_container_width=True, hide_index=True)


def show_dataset() -> None:
    st.title("UCI Dataset Explorer")
    st.caption(
        "Public Cleveland Heart Disease dataset used for the proposed "
        "machine-learning project."
    )

    try:
        dataset = load_uci_dataset()
    except FileNotFoundError as error:
        st.error(str(error))
        return

    first, second, third = st.columns(3)
    first.metric("Records", f"{len(dataset):,}")
    second.metric("Features", len(dataset.columns) - 1)
    third.metric(
        "Heart-disease cases",
        f"{dataset['target'].ne(0).sum():,}",
    )

    left, right = st.columns(2)
    with left:
        chart = px.histogram(
            dataset,
            x="age",
            nbins=20,
            title="Age distribution",
            labels={"age": "Age (years)", "count": "Records"},
        )
        st.plotly_chart(chart, use_container_width=True)
    with right:
        chart = px.histogram(
            dataset,
            x="chol",
            nbins=20,
            title="Cholesterol distribution",
            labels={"chol": "Cholesterol (mg/dl)", "count": "Records"},
        )
        st.plotly_chart(chart, use_container_width=True)

    st.subheader("Dataset preview")
    st.dataframe(dataset.head(20), use_container_width=True, hide_index=True)
    st.info(
        "The original target ranges from 0 to 4. For binary classification "
        "in later work, values 1-4 can be combined as heart-disease cases."
    )


def demo_indicator_score(
    age: int,
    chest_pain: str,
    resting_bp: int,
    cholesterol: int,
    max_heart_rate: int,
    exercise_angina: str,
) -> tuple[int, list[str]]:
    flags = [
        (age >= 55, "Age is 55 or above"),
        (chest_pain == "Asymptomatic", "Chest pain is asymptomatic"),
        (resting_bp >= 140, "Resting blood pressure is 140 mm Hg or above"),
        (cholesterol >= 240, "Cholesterol is 240 mg/dl or above"),
        (max_heart_rate < 130, "Maximum heart rate is below 130 bpm"),
        (exercise_angina == "Yes", "Exercise-induced angina is marked yes"),
    ]
    matched = [description for condition, description in flags if condition]
    return len(matched), matched


def show_prediction() -> None:
    st.title("Prediction Demo")
    st.warning(
        "This is a classroom simulation, not a trained or clinically "
        "validated model. Do not use it for medical decisions."
    )

    with st.form("prediction_form"):
        left, right = st.columns(2)
        with left:
            age = st.number_input("Age (years)", 18, 100, 52)
            chest_pain = st.selectbox(
                "Chest-pain category",
                ["Typical", "Atypical", "Non-anginal", "Asymptomatic"],
            )
            resting_bp = st.number_input(
                "Resting blood pressure (mm Hg)", 70, 250, 125
            )
        with right:
            cholesterol = st.number_input(
                "Cholesterol (mg/dl)", 80, 700, 210
            )
            max_heart_rate = st.number_input(
                "Maximum heart rate (bpm)", 40, 250, 145
            )
            exercise_angina = st.selectbox(
                "Exercise-induced angina",
                ["No", "Yes"],
            )
        submitted = st.form_submit_button("Run demo", type="primary")

    if submitted:
        score, matched = demo_indicator_score(
            age,
            chest_pain,
            resting_bp,
            cholesterol,
            max_heart_rate,
            exercise_angina,
        )
        st.subheader("Demonstration output")
        st.metric("Matching indicators", f"{score} / 6")
        if score >= 3:
            st.info("Several example indicators matched.")
        else:
            st.info("Fewer example indicators matched.")
        for item in matched:
            st.write(f"- {item}")
        if not matched:
            st.write("No example indicators matched.")


def main() -> None:
    init_db()
    st.session_state.setdefault("authenticated", False)
    st.session_state.setdefault("username", "")

    if not st.session_state["authenticated"]:
        show_authentication()
        return

    with st.sidebar:
        st.write(f"Signed in as **{st.session_state['username']}**")
        page = st.radio(
            "Navigation",
            ["Overview", "UCI Dataset", "Prediction Demo"],
        )
        st.divider()
        st.caption("Educational demonstration - not medical advice.")
        if st.button("Log out"):
            st.session_state["authenticated"] = False
            st.session_state["username"] = ""
            st.rerun()

    if page == "Overview":
        show_overview(make_demo_data())
    elif page == "UCI Dataset":
        show_dataset()
    else:
        show_prediction()


if __name__ == "__main__":
    main()
