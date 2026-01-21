import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# 1. Load dataset
data = pd.read_csv('data/student_career.csv')

# 2. Separate features and target
X = data.drop('Career', axis=1)
y = data['Career']

# 3. Split into training and testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Train Random Forest model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# 5. Save model to file
joblib.dump(model, 'model/career_model.pkl')

# 6. Check accuracy
accuracy = model.score(X_test, y_test)
print(f"Model trained! Accuracy: {accuracy*100:.2f}%")
