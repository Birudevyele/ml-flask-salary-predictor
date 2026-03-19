# 💼 ML Salary Predictor — Flask + Scikit-learn + MySQL

A full-stack Machine Learning web application that predicts salary based on professional profile inputs. Built with **Flask**, **Random Forest ML model**, and **MySQL** for storing prediction history.

---

## 🚀 Features

- 🤖 **ML-powered predictions** using Random Forest Regressor (Scikit-learn)
- 🌐 **Full-stack web app** with Flask backend and HTML/CSS frontend
- 🗄️ **MySQL integration** — saves all predictions to a database
- 📡 **REST API endpoint** for JSON-based predictions
- 📜 **Prediction history page** — view & delete past records
- 📱 **Responsive UI** — works on mobile and desktop

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask, REST API |
| ML Model | Scikit-learn (Random Forest) |
| Database | MySQL |
| Frontend | HTML, CSS, Jinja2 |
| Version Control | GitHub |

---

## 📁 Project Structure

```
ml-flask-salary-predictor/
│
├── app.py                  # Main Flask application & routes
├── train_model.py          # ML model training script
├── database.py             # MySQL connection & queries
├── requirements.txt        # Python dependencies
│
├── model/
│   ├── salary_model.pkl    # Trained ML model (generated)
│   └── encoders.pkl        # Label encoders (generated)
│
├── templates/
│   ├── index.html          # Home / Prediction form
│   ├── result.html         # Prediction result page
│   └── history.html        # Prediction history page
│
└── static/
    └── style.css           # App stylesheet
```

---

## ⚙️ Setup & Run

### 1. Clone the repository
```bash
git clone https://github.com/your-username/ml-flask-salary-predictor.git
cd ml-flask-salary-predictor
```

### 2. Create virtual environment & install dependencies
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure MySQL
Open `database.py` and update your credentials:
```python
DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",
    "password": "your_mysql_password",
    "database": "salary_predictor_db"
}
```

### 4. Train the ML Model
```bash
python train_model.py
```

### 5. Run the Flask App
```bash
python app.py
```

Visit: **http://localhost:5000**

---

## 📡 REST API Usage

**Endpoint:** `POST /api/predict`

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "years_experience": 3,
    "education": "Master'\''s",
    "job_role": "Data Scientist",
    "num_skills": 8,
    "num_projects": 4
  }'
```

**Response:**
```json
{
  "status": "success",
  "predicted_salary": "₹12.45 LPA",
  "input": { ... }
}
```

---

## 📊 Supported Job Roles
- Data Analyst
- Software Developer
- Data Scientist
- Web Developer
- ML Engineer

---

## 👤 Author

**Birudev Yele**
- 🔗 [LinkedIn]([https://linkedin.com](https://www.linkedin.com/in/birudev-yele-a26a3319b/))
- 💻 [GitHub]([https://github.com](https://github.com/Birudevyele))
- 📧 birudevyele2000@gmail.com

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
