import streamlit as st
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="HealthBuddy Local",
    page_icon="🌿",
    layout="centered",
)

# --- KNOWLEDGE BASE FILE DEFINITIONS ---
# This dictionary maps the topics to their corresponding filenames.
ALL_KNOWLEDGE_FILES = {
    # Goal-specific files
    "Nutrition (Muscle Gain)": "nutrition_musclegain.txt",
    "Nutrition (Fat Loss)": "nutrition_fatloss.txt",
    "Workouts (Fat Loss)": "workouts_fatloss.txt",
    "Workouts (Chest & Back)": "workouts_chest_back.txt",
    "Workouts (Legs & Shoulders)": "workouts_legs_shoulders.txt",
    "Workouts (Arms & Core)": "workouts_arms_core.txt",
    # Core wellness files
    "Sleep": "sleep.txt",
    "Hydration": "hydration.txt",
    "Mental Health": "mental_health.txt"
}

# --- SIDEBAR FOR GOAL SELECTION ---
st.sidebar.title("Your Fitness Goal")
user_goal = st.sidebar.radio(
    "Select your primary goal:",
    ("Muscle Gain", "Fat Loss"),
    key="goal_selector"
)

# --- DYNAMIC KNOWLEDGE BASE LOADING ---
def get_files_for_goal(goal):
    """Selects the relevant knowledge base files based on the user's goal."""
    # Start with the core files that apply to everyone.
    files_to_load = {
        "Sleep": ALL_KNOWLEDGE_FILES["Sleep"],
        "Hydration": ALL_KNOWLEDGE_FILES["Hydration"],
        "Mental Health": ALL_KNOWLEDGE_FILES["Mental Health"],
    }
    # Add goal-specific files.
    if goal == "Muscle Gain":
        files_to_load["Nutrition"] = ALL_KNOWLEDGE_FILES["Nutrition (Muscle Gain)"]
        files_to_load["Chest & Back Workout"] = ALL_KNOWLEDGE_FILES["Workouts (Chest & Back)"]
        files_to_load["Legs & Shoulders Workout"] = ALL_KNOWLEDGE_FILES["Workouts (Legs & Shoulders)"]
        files_to_load["Arms & Core Workout"] = ALL_KNOWLEDGE_FILES["Workouts (Arms & Core)"]
    else:  # Fat Loss
        files_to_load["Nutrition"] = ALL_KNOWLEDGE_FILES["Nutrition (Fat Loss)"]
        files_to_load["Fat Loss Workouts"] = ALL_KNOWLEDGE_FILES["Workouts (Fat Loss)"]
    return files_to_load

def load_knowledge_content(files_config):
    """Loads the content from the selected text files."""
    documents = {}
    for topic, filepath in files_config.items():
        if os.path.exists(filepath):
            with open(filepath, "r", encoding="utf-8") as f:
                documents[topic] = f.read()
        else:
            # Provide a helpful message if a file is missing.
            documents[topic] = f"**File not found:** Please create `{filepath}` to see content here."
    return documents

# --- MAIN APPLICATION UI ---
st.title(f"🌿 HealthBuddy: Your Guide to {user_goal}")
st.markdown("Your local assistant for general wellness information, tailored to your goals.")
st.markdown("---")

# Get the correct file configuration and load the content.
knowledge_base_files = get_files_for_goal(user_goal)
knowledge_content = load_knowledge_content(knowledge_base_files)

# Display the content in collapsible sections.
st.header(f"Topics for {user_goal}")
if knowledge_content:
    for topic, content in knowledge_content.items():
        with st.expander(f"**{topic}**"):
            st.markdown(content)
else:
    st.warning("No knowledge base files were found. Please make sure your `.txt` files are in the same folder as the app.")

st.markdown("---")
st.markdown("© HealthBuddy - Running Locally")
