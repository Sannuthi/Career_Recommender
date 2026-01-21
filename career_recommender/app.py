from flask import Flask, request, render_template
import joblib

app = Flask(__name__)
model = joblib.load('model/career_model.pkl')

@app.route('/', methods=['GET', 'POST'])
def home():
    career = None

    if request.method == 'POST':
        features = [
            int(request.form['python']),
            int(request.form['ml']),
            int(request.form['sql']),
            int(request.form['electronics']),
            int(request.form['communication']),
            float(request.form['cgpa'])
        ]

        career = model.predict([features])[0]

    return render_template('index.html', career=career)

if __name__ == '__main__':
    app.run(debug=True)
