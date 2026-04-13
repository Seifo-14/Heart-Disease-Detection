from rules import HeartDiseaseExpert
from experta import Fact

def get_user_input():
    print("=== Heart Disease Risk Assessment System ===")
    print("Please enter the patient's information:")
    
    try:
        age = int(input("Age (years): "))
        cholesterol = int(input("Cholesterol (mg/dl): "))
        blood_pressure = int(input("Resting Blood Pressure (mm Hg): "))
        bmi = float(input("BMI: "))
        fbs = int(input("Fasting Blood Sugar (mg/dl): "))
        max_heart_rate = int(input("Maximum Heart Rate Achieved: "))
        
        smoking = input("Smoker? (Yes/No): ").strip().capitalize()
        exercise = input("Exercise Frequency? (Regular/Moderate/None): ").strip().capitalize()
        chest_pain = input("Chest Pain Present? (Yes/No): ").strip().capitalize()
        
        patient = {
            "age": age,
            "cholesterol": cholesterol,
            "blood_pressure": blood_pressure,
            "bmi": bmi,
            "fbs": fbs,
            "max_heart_rate": max_heart_rate,
            "smoking": smoking,
            "exercise": exercise,
            "chest_pain": chest_pain
        }
        return patient
    except ValueError:
        print("Invalid input. Please enter numerical values where appropriate.")
        return None

if __name__ == "__main__":
    engine = HeartDiseaseExpert()
    engine.reset()
    
    patient_data = get_user_input()
    
    if patient_data:
        print("\nAssessing risk based on patient profile...")
        for k, v in patient_data.items():
            engine.declare(Fact(**{k: v}))
        
        engine.run()