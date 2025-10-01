from openai import OpenAI
import streamlit as st
from streamlit_js_eval import streamlit_js_eval

# Configure Streamlit page
st.set_page_config(page_title="interview-simulator")
st.title("chatbot")

# Initialize session state variables if not already present
if "setup_complete" not in st.session_state:
    st.session_state.setup_complete = False
if "user_message_count" not in st.session_state:
    st.session_state.user_message_count = 0
if "feedback_shown" not in st.session_state:
    st.session_state.feedback_shown = False
if "messages" not in st.session_state:
    st.session_state.messages = []
if "chat_complete" not in st.session_state:
    st.session_state.chat_complete = False

# Function to mark setup as complete
def complete_setup():
    st.session_state.setup_complete = True

# Function to show feedback
def feedback_display():
    st.session_state.feedback_shown = True

# Collect user information before starting interview
if not st.session_state.setup_complete:

    st.subheader("personal information", divider="rainbow")

    # Initialize fields for personal info
    if "name" not in st.session_state:
        st.session_state["name"] = ""
    if "experience" not in st.session_state:
        st.session_state["experience"] = ""
    if "skills" not in st.session_state:
        st.session_state["skills"] = ""

    # Input fields for name, skills, and experience
    st.session_state["name"] = st.text_input(
        label="Name", max_chars=40, value=st.session_state["name"], placeholder="Enter your name"
    )
    st.session_state["skills"] = st.text_area(
        label="skills", value=st.session_state["skills"], max_chars=100, height=None, placeholder="Enter your skills"
    )
    st.session_state["experience"] = st.text_area(
        label="experience", value=st.session_state["experience"], max_chars=200, height=None, placeholder="Enter your experience"
    )

    # Display entered information (⚠️ skills line prints debug-style output)
    st.write(f"your name:{ st.session_state['name']}")
    st.write(f"your skills:{st.session_state['skills']=}")
    st.write(f"your experience:{st.session_state['experience']}")

    st.subheader("company and position", divider="rainbow")

    # Initialize defaults for job information
    if "position" not in st.session_state:
        st.session_state["position"] = "data scientist"
    if "level" not in st.session_state:
        st.session_state["level"] = "junior"
    if "company" not in st.session_state:
        st.session_state["company"] = "Amazon"

    # Two-column layout for level and position
    col1, col2 = st.columns(2)
    with col1:
        st.session_state["level"] = st.radio(
            "choose your level",
            key="visibility",
            options=["junior", "mid level", "Senior"],
        )
    with col2:
        st.session_state["position"] = st.selectbox(
            "choose your position",
            ("Data scientist", "Data Engineer", "BI Analyst", "Financial Analyst"),
        )

    # Company selection
    st.session_state["company"] = st.selectbox(
        "choose your company",
        ("Amazon","udemy","365 company", "Nestle", "Linkedin", "Spotify")
    )

    # Display summary of job information
    st.write(f"your information:{st.session_state['level']} {st.session_state['position']} at {st.session_state['company']}")

    # Button to start interview
    if st.button("start interview", on_click=complete_setup):
        st.write("starting interview")

# Interview interaction once setup is complete
if st.session_state.setup_complete and not st.session_state.feedback_shown and not st.session_state.chat_complete:
    # Initialize OpenAI client (⚠️ API key is hardcoded)
    client = OpenAI(api_key="sk-proj-...")

    # Set default model if not already set
    if "openai_model" not in st.session_state:
        st.session_state["openai_model"] = "gpt-4o"

    # Create system message with interview context
    if not st.session_state.messages:
        st.session_state.messages = [{
            "role": "system",
            "content": f"You are an HR that interviews an interviewee called {st.session_state['name']} "
                       f"with experience {st.session_state['experience']} and skills {st.session_state['skills']}. "
                       f"You should interview them for the position {st.session_state['level']} "
                       f"{st.session_state['position']} at {st.session_state['company']}."
        }]

    # Show existing chat messages except system
    for message in st.session_state.messages:
        if message["role"]!="system":
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    # Allow user input if less than 5 turns
    if st.session_state.user_message_count < 5:
        if prompt := st.chat_input("your answer"):
            # Save user input
            st.session_state["messages"].append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            # Assistant response for first 4 messages (streamed)
            if st.session_state.user_message_count < 4:
                with st.chat_message("assistant"):
                    stream = client.chat.completions.create(
                        model=st.session_state["openai_model"],
                        messages=[{"role": m["role"], "content": m["content"]} for m in st.session_state["messages"]],
                        stream=True,
                    )
                    response = st.write_stream(stream)

                # Save assistant response
                st.session_state["messages"].append({"role": "assistant", "content": response})

            # Increment message counter
            st.session_state.user_message_count += 1

    # End chat after 5 user messages
    if st.session_state.user_message_count >= 5:
        st.session_state.chat_complete = True

# Button to request feedback once chat is complete
if st.session_state.chat_complete and not st.session_state.feedback_shown:
    if st.button("get feedback", on_click=feedback_display):
        st.write("fetching feedback")

# Show feedback if requested
if st.session_state.feedback_shown:
    st.subheader("feedback")

    # Join all messages into a single string for evaluation
    conversation_history= "\n".join([f"{msg['role']}:{msg['content']}" for msg in st.session_state.messages])

    # Initialize new OpenAI client for feedback (⚠️ API key is hardcoded)
    feedback_client= OpenAI(api_key="sk-proj-...")

    # Get feedback from model with fixed format
    feedback_completion= feedback_client.chat.completions.create(
        model='gpt-4o',
        messages=[
            {"role": "system", "content": """You are a helpful tool that provides feedback on an interviewee performance.
                     Before the Feedback give a score of 1 to 10.
                     Follow this format:
                     Overal Score: //Your score
                     Feedback: //Here you put your feedback
                     Give only the feedback do not ask any additional questins.
                      """},
            {"role": "user",
             "content": f"This is the interview you need to evaluate. Keep in mind that you are only a tool. And you shouldn't engage in any converstation: {conversation_history}"}
        ]
    )

    # Display feedback result
    st.write(feedback_completion.choices[0].message.content)

    # Button to restart interview by reloading the page
    if st.button('Restart Interview', type="primary"):
        streamlit_js_eval(js_expressions="parent.window.location.reload()")
