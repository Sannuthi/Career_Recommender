AI-Driven Student Career Recommendation System

An end-to-end machine learning–based web application that recommends suitable career paths for students based on their skills and academic performance. The system uses a supervised ML model and provides real-time predictions through a Flask web interface.

📌 Project Overview

Choosing the right career can be challenging for students. This project leverages Artificial Intelligence and Machine Learning to analyze a student’s skill set and CGPA, and recommend the most suitable career path based on learned patterns from data.

✨ Features

Skill-based career recommendation

Supervised Machine Learning (Classification)

Real-time predictions using Flask

Clean and responsive HTML UI

Beginner-friendly and easy to extend

🛠️ Tech Stack

Programming Language: Python

Libraries: Pandas, NumPy, Scikit-learn, Joblib

Web Framework: Flask

Frontend: HTML, CSS

📂 Project Structure
career_recommender/
│
├── data/
│   └── student_career.csv
│
├── model/
│   └── career_model.pkl
│
├── templates/
│   └── index.html
│
├── train_model.py
├── app.py
└── README.md

⚙️ How It Works

User enters skill ratings and CGPA

Input data is passed to a trained ML model

Model predicts the most suitable career

Recommendation is displayed on the web page

🚀 Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/your-username/AI-Career-Recommendation.git
cd career_recommender

2️⃣ Install Dependencies
pip install pandas scikit-learn joblib flask

3️⃣ Train the Model
python train_model.py

4️⃣ Run the Application
python app.py


Open your browser and go to:

http://127.0.0.1:5000/

📊 Dataset

The dataset contains:

Skill ratings (0–10)

CGPA (0–10)

Career labels (e.g., Data Scientist, AI Engineer, Embedded Engineer)

Note: The dataset is manually created for learning and demonstration purposes.

🎯 Use Case

Helps students explore career options

Demonstrates practical use of ML in decision-making

Suitable as a beginner to intermediate AI/ML project

🔮 Future Enhancements

Multiple career recommendations

Confidence score for predictions

Skill gap analysis

Database integration

Deployment on cloud platforms

👨‍💻 Author

Developed as a learning project to understand Machine Learning, Flask, and end-to-end AI application development.