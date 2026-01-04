from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()
#os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
os.getenv("GOOGLE_API_KEY")
print("Google API Key Loaded:", os.getenv("GOOGLE_API_KEY"))

#Dietary Planner Agent 
dietary_planner_agent = Agent(
    model=Gemini(id="gemini-2.5-flash",api_key=os.getenv("GOOGLE_API_KEY")),
    tools=[DuckDuckGoTools()],
    name="Dietary Planner Agent",
    description="An AI agent that Creates personalized dietary plans based on user input.",
    instructions=[
        "Generate a diet plan with breakfast, lunch, dinner, and snacks.",
        "Consider dietary preferences like Keto, Vegetarian, or Low Carb.",
        "Ensure proper hydration and electrolyte balance.",
        "Provide nutritional breakdown including macronutrients and vitamins.",
        "Suggest meal preparation tips for easy implementation.",
        "If necessary, search the web using DuckDuckGo for additional information.",
    ],
    role="Dietitian Expert"
)

# Function to get a personalized meal plan
def get_meal_plan(age, weight, height, activity_level, dietary_preference, fitness_goal):
    prompt = (f"Create a personalized meal plan for a {age}-year-old person, weighing {weight}kg, "
              f"{height}cm tall, with an activity level of '{activity_level}', following a "
              f"'{dietary_preference}' diet, aiming to achieve '{fitness_goal}'.")
    return dietary_planner_agent.run(prompt)


#Fitness Planner Agent
fitness_planner_agent = Agent(
    model=Gemini(id="gemini-2.5-flash",api_key=os.getenv("GOOGLE_API_KEY")),
    tools=[DuckDuckGoTools()],
    name="Fitness Planner Agent",
    description="An AI agent that Generates customized workout routines based on fitness goals.",
    instructions=[
        "Create a workout plan including warm-ups, main exercises, and cool-downs.",
        "Adjust workouts based on fitness level: Beginner, Intermediate, Advanced.",
        "Consider weight loss, muscle gain, endurance, or flexibility goals.",
        "Provide safety tips and injury prevention advice.",
        "Suggest progress tracking methods for motivation.",
        "If necessary, search the web using DuckDuckGo for additional information.",
    ],
    role="Fitness Expert"
)   

# Function to get a personalized fitness plan
def get_fitness_plan(age, weight, height, activity_level, fitness_goal):
    prompt = (f"Generate a workout plan for a {age}-year-old person, weighing {weight}kg, "
              f"{height}cm tall, with an activity level of '{activity_level}', "
              f"aiming to achieve '{fitness_goal}'. Include warm-ups, exercises, and cool-downs.")
    return fitness_planner_agent.run(prompt)


team_lead = Agent(
    model=Gemini(id="gemini-2.5-flash",api_key=os.getenv("GOOGLE_API_KEY")),
    description="Combines diet and workout plans into a holistic health strategy.",
    instructions=[
        "Merge personalized diet and fitness plans for a comprehensive approach, Use Tables if possible.",
        "Ensure alignment between diet and exercise for optimal results.",
        "Suggest lifestyle tips for motivation and consistency.",
        "Provide guidance on tracking progress and adjusting plans over time.",
    ],
    markdown=True
)
# Function to get a full health plan
def get_full_health_plan(name, age, weight, height, activity_level, dietary_preference, fitness_goal):
    print("Generating meal plan...")
    meal_plan = get_meal_plan(age, weight, height, activity_level, dietary_preference, fitness_goal)
    print("Generating fitness plan...")
    fitness_plan = get_fitness_plan(age, weight, height, activity_level, fitness_goal)
    
    return team_lead.run(
        f"Greet the customer,{name}\n\n"
        f"User Information: {age} years old, {weight}kg, {height}cm, activity level: {activity_level}.\n\n"
        f"Fitness Goal: {fitness_goal}\n\n"
        f"Meal Plan:\n{meal_plan}\n\n"
        f"Workout Plan:\n{fitness_plan}\n\n"
        f"Provide a holistic health strategy integrating both plans."
    )

# Streamlit App
st.set_page_config(page_title="AI Health & Fitness Plan", page_icon="🏋️‍♂️", layout="wide")
st.title("🏋️‍♂️ AI Health & Fitness Planner")
st.sidebar.header("⚙️ Health & Fitness Inputs")
st.sidebar.subheader("Personalize Your Fitness Plan")

# User inputs for personal information and fitness goals
name = st.sidebar.text_input("Name", placeholder="John Doe")
age = st.sidebar.number_input("Age (in years)", min_value=10, max_value=100, value=25)
weight = st.sidebar.number_input("Weight (in kg)", min_value=30, max_value=200, value=70)
height = st.sidebar.number_input("Height (in cm)", min_value=100, max_value=250, value=170)
activity_level = st.sidebar.selectbox("Activity Level", ["Low", "Moderate", "High"])
dietary_preference = st.sidebar.selectbox("Dietary Preference", ["Keto", "Vegetarian", "Low Carb", "Balanced"])
fitness_goal = st.sidebar.selectbox("Fitness Goal", ["Weight Loss", "Muscle Gain", "Endurance", "Flexibility"])
if st.sidebar.button("Generate Health & Fitness Plan",type="primary"):
    if not age or not weight or not height:
        st.sidebar.warning("Please fill in all required fields.")
    else:
        with st.spinner("Generating your personalized health & fitness plan..."):
            try:
                full_plan = get_full_health_plan(name, age, weight, height, activity_level, dietary_preference, fitness_goal)
            except Exception as e:
                st.error(f"An error occurred while generating the plan: {e}")
                full_plan = None
            if full_plan:
                st.markdown(f"## Personalized Health & Fitness Plan for {name}")
                st.markdown(full_plan.content)
            else:
                st.error("Failed to generate the health & fitness plan. Please try again later.")
