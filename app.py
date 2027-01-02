import os
import google.generativeai as genai
from flask import Flask, render_template, request
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

api_key = os.getenv("GEMINI_API_KEY")

if api_key:
    genai.configure(api_key=api_key)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    name = request.form.get("name")
    age = request.form.get("age")
    preference = request.form.get("preference")
    goal = request.form.get("goal")
    allergies = request.form.get("allergies")
    activity = request.form.get("activity")

    if not api_key:
        return render_template(
            "index.html",
            error="API key is missing. Please check your .env file."
        )

    prompt = f"""
    Create a general healthy one-day meal plan.
    Name: {name}
    Age: {age}
    Food preference: {preference}
    Goal: {goal}
    Food allergies: {allergies}
    Activity level: {activity}

    Include breakfast, lunch, dinner and snacks.
    Give approximate calorie information.
    Avoid the listed allergies.
    Keep the suggestions simple and affordable.
    This is general food guidance, not medical advice.
    """

    try:
        model = genai.GenerativeModel("gemini-2.0-flash")
        response = model.generate_content(prompt)
        diet_plan = response.text

        return render_template(
            "index.html",
            diet_plan=diet_plan,
            user_name=name
        )

    except Exception as e:
        return render_template(
            "index.html",
            error="Unable to generate the diet plan. Please try again."
        )

if __name__ == "__main__":
    app.run(debug=True)