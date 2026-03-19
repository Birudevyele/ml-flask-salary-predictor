
import os
import pickle
import numpy as np
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from database import init_db, save_prediction, get_all_predictions, delete_prediction

# ── App Setup ─────────────────────────────────────────────────────────────────
app = Flask(__name__)
app.secret_key = "salary_predictor_secret_key_2024"

# ── Load ML Model & Encoders ──────────────────────────────────────────────────
MODEL_PATH    = os.path.join("model", "salary_model.pkl")
ENCODERS_PATH = os.path.join("model", "encoders.pkl")

def load_model():
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    with open(ENCODERS_PATH, "rb") as f:
        encoders = pickle.load(f)
    return model, encoders

try:
    model, encoders = load_model()
    print("✅ ML Model loaded successfully.")
except FileNotFoundError:
    model, encoders = None, None
    print("⚠️  Model not found. Run train_model.py first!")


# ── Helper: Make Prediction ───────────────────────────────────────────────────
def predict_salary(years_exp, education, job_role, num_skills, num_projects):
    """Encodes inputs and returns predicted salary in LPA."""
    if model is None or encoders is None:
        return None, "Model not loaded. Run train_model.py first."

    try:
        edu_enc  = encoders["education"].transform([education])[0]
        role_enc = encoders["job_role"].transform([job_role])[0]

        features = np.array([[years_exp, edu_enc, role_enc,
                               num_skills, num_projects]])
        salary = round(float(model.predict(features)[0]), 2)
        return salary, None
    except ValueError as e:
        return None, f"Invalid input: {str(e)}"


# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Home page — prediction form."""
    education_options = ["Bachelor's", "Master's", "PhD"]
    job_role_options  = ["Data Analyst", "Software Developer",
                         "Data Scientist", "Web Developer", "ML Engineer"]
    return render_template("index.html",
                           education_options=education_options,
                           job_role_options=job_role_options)


@app.route("/predict", methods=["POST"])
def predict():
    """Handles form submission, runs prediction, saves to DB."""
    try:
        name         = request.form.get("name", "Anonymous").strip()
        years_exp    = int(request.form.get("years_experience", 0))
        education    = request.form.get("education")
        job_role     = request.form.get("job_role")
        num_skills   = int(request.form.get("num_skills", 5))
        num_projects = int(request.form.get("num_projects", 2))

        # Validate ranges
        if not (0 <= years_exp <= 30):
            flash("Years of experience must be between 0 and 30.", "error")
            return redirect(url_for("index"))
        if not (1 <= num_skills <= 20):
            flash("Number of skills must be between 1 and 20.", "error")
            return redirect(url_for("index"))
        if not (0 <= num_projects <= 20):
            flash("Number of projects must be between 0 and 20.", "error")
            return redirect(url_for("index"))

        # Run prediction
        salary, error = predict_salary(
            years_exp, education, job_role, num_skills, num_projects
        )

        if error:
            flash(error, "error")
            return redirect(url_for("index"))

        # Save to MySQL
        save_prediction(name, years_exp, education, job_role,
                        num_skills, num_projects, salary)

        flash(f"✅ Predicted Salary for {name}: ₹{salary} LPA", "success")
        return render_template("result.html",
                               name=name,
                               salary=salary,
                               years_exp=years_exp,
                               education=education,
                               job_role=job_role,
                               num_skills=num_skills,
                               num_projects=num_projects)

    except (ValueError, TypeError) as e:
        flash(f"Invalid input data: {str(e)}", "error")
        return redirect(url_for("index"))


@app.route("/history")
def history():
    """Shows all past predictions from MySQL."""
    predictions = get_all_predictions()
    return render_template("history.html", predictions=predictions)


@app.route("/delete/<int:pred_id>", methods=["POST"])
def delete(pred_id):
    """Deletes a prediction by ID."""
    delete_prediction(pred_id)
    flash("🗑️ Record deleted successfully.", "info")
    return redirect(url_for("history"))


# ── REST API Endpoint ─────────────────────────────────────────────────────────

@app.route("/api/predict", methods=["POST"])
def api_predict():
    """
    JSON REST API endpoint for salary prediction.

    Request Body (JSON):
    {
        "years_experience": 3,
        "education": "Master's",
        "job_role": "Data Scientist",
        "num_skills": 8,
        "num_projects": 4
    }
    """
    data = request.get_json()

    if not data:
        return jsonify({"error": "No JSON data provided"}), 400

    required_fields = ["years_experience", "education",
                       "job_role", "num_skills", "num_projects"]
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing field: {field}"}), 400

    salary, error = predict_salary(
        data["years_experience"],
        data["education"],
        data["job_role"],
        data["num_skills"],
        data["num_projects"]
    )

    if error:
        return jsonify({"error": error}), 500

    return jsonify({
        "status":           "success",
        "predicted_salary": f"₹{salary} LPA",
        "input":            data
    }), 200


# ── Run App ───────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    init_db()           # Initialize MySQL DB & tables
    app.run(debug=True, host="0.0.0.0", port=5000)