import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import joblib
import os
import json

def train_and_evaluate():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, "data", "cleaned_data.csv")
    
    if not os.path.exists(data_path):
        print("Please run utils/data_processing.py first to generate cleaned_data.csv")
        return
        
    df = pd.read_csv(data_path)
    
    # Assuming target is the last column or named 'target'
    target_col = 'target'
    X = df.drop(target_col, axis=1)
    y = df[target_col]
    
    # Save the feature names so the UI knows what to ask for
    joblib.dump(list(X.columns), os.path.join(os.path.dirname(__file__), "model_features.pkl"))
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training Decision Tree Model with Hyperparameter Tuning...")
    # Hyperparameter tuning
    param_grid = {
        'max_depth': [None, 3, 5, 10, 15],
        'min_samples_split': [2, 5, 10],
        'min_samples_leaf': [1, 2, 5]
    }
    
    base_model = DecisionTreeClassifier(random_state=42)
    grid_search = GridSearchCV(estimator=base_model, param_grid=param_grid, cv=5, scoring='accuracy', n_jobs=-1)
    grid_search.fit(X_train, y_train)
    
    best_model = grid_search.best_estimator_
    print(f"Best Parameters: {grid_search.best_params_}")
    
    # Evaluation
    predictions = best_model.predict(X_test)
    acc = accuracy_score(y_test, predictions)
    prec = precision_score(y_test, predictions)
    rec = recall_score(y_test, predictions)
    f1 = f1_score(y_test, predictions)
    
    print("\n--- Model Evaluation (Test Set) ---")
    print(f"Accuracy:  {acc:.4f}")
    print(f"Precision: {prec:.4f}")
    print(f"Recall:    {rec:.4f}")
    print(f"F1-score:  {f1:.4f}")
    
    # Save Model
    model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
    joblib.dump(best_model, model_path)
    print(f"\nModel saved to {model_path}")
    
    # Save metrics for report
    metrics = {
        "accuracy": acc,
        "precision": prec,
        "recall": rec,
        "f1_score": f1
    }
    with open(os.path.join(base_dir, "reports", "dt_metrics.json"), "w") as f:
        json.dump(metrics, f)

if __name__ == "__main__":
    train_and_evaluate()