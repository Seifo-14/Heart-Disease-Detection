# Heart Disease Detection System

## Features
- Data preprocessing
- Rule-based expert system
- Decision Tree model
- Visualization
- Streamlit UI

- 
1-Setup Instructions

 1. Clone repository
git clone https://github.com/your-username/Heart_Disease_Detection.git

 2. Go to project folder
cd Heart_Disease_Detection

 3. Create virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate   # Windows

 4. Install dependencies
pip install -r requirements.txt

2-how to run
pip install -r requirements.txt
python ml_model/train_model.py
streamlit run ui/app.py

3- Example Usage
Input:
Age: 55  
Cholesterol: 240  
Thalach: 120  
Oldpeak: 2.5  

Output:
High risk detected → Decision Tree / Expert System prediction


