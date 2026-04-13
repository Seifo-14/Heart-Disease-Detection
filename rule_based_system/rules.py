from experta import *

class HeartDiseaseExpert(KnowledgeEngine):

    @DefFacts()
    def _initial_action(self):
        yield Fact(action="assess_risk")

    # Rule 1: High cholesterol and older age -> High Risk
    @Rule(Fact(action="assess_risk"),
          Fact(cholesterol=MATCH.chol), 
          TEST(lambda chol: chol > 240),
          Fact(age=MATCH.age), 
          TEST(lambda age: age > 50))
    def rule_1(self):
        self.declare(Fact(risk="High"))
        print("[Rule 1 Fired] High cholesterol and older age detected. Risk: HIGH")

    # Rule 2: High blood pressure and smoking -> High Risk
    @Rule(Fact(action="assess_risk"),
          Fact(blood_pressure=MATCH.bp), 
          TEST(lambda bp: bp > 140),
          Fact(smoking=MATCH.smoking), 
          TEST(lambda smoking: smoking == "Yes" or smoking == "1"))
    def rule_2(self):
        self.declare(Fact(risk="High"))
        print("[Rule 2 Fired] High blood pressure and smoking detected. Risk: HIGH")

    # Rule 3: Regular exercise and normal BMI -> Low Risk
    @Rule(Fact(action="assess_risk"),
          Fact(exercise=MATCH.ex), 
          TEST(lambda ex: ex == "Regular" or ex == "1"),
          Fact(bmi=MATCH.bmi), 
          TEST(lambda bmi: bmi < 25))
    def rule_3(self):
        self.declare(Fact(risk="Low"))
        print("[Rule 3 Fired] Regular exercise and healthy BMI detected. Risk: LOW")

    # Rule 4: Severe High Blood Pressure -> High Risk
    @Rule(Fact(action="assess_risk"),
          Fact(blood_pressure=MATCH.bp), 
          TEST(lambda bp: bp > 160))
    def rule_4(self):
        self.declare(Fact(risk="High"))
        print("[Rule 4 Fired] Severe high blood pressure detected. Risk: HIGH")

    # Rule 5: Healthy lifestyle overall -> Low Risk
    @Rule(Fact(action="assess_risk"),
          Fact(cholesterol=MATCH.chol), 
          TEST(lambda chol: chol < 200),
          Fact(blood_pressure=MATCH.bp), 
          TEST(lambda bp: bp < 120),
          Fact(smoking="No"))
    def rule_5(self):
        self.declare(Fact(risk="Low"))
        print("[Rule 5 Fired] Healthy stats (Cholesterol < 200, BP < 120, Non-smoker). Risk: LOW")

    # Rule 6: High fasting blood sugar and older age -> High Risk
    @Rule(Fact(action="assess_risk"),
          Fact(fbs=MATCH.fbs), 
          TEST(lambda fbs: fbs > 120),
          Fact(age=MATCH.age), 
          TEST(lambda age: age > 60))
    def rule_6(self):
        self.declare(Fact(risk="High"))
        print("[Rule 6 Fired] High fasting blood sugar and older age. Risk: HIGH")

    # Rule 7: No exercise and obese BMI -> High Risk
    @Rule(Fact(action="assess_risk"),
          Fact(exercise="None"),
          Fact(bmi=MATCH.bmi), 
          TEST(lambda bmi: bmi >= 30))
    def rule_7(self):
        self.declare(Fact(risk="High"))
        print("[Rule 7 Fired] No exercise and BMI in obese range. Risk: HIGH")

    # Rule 8: Low Max Heart Rate in elderly -> Medium Risk
    @Rule(Fact(action="assess_risk"),
          Fact(max_heart_rate=MATCH.mhr), 
          TEST(lambda mhr: mhr < 100),
          Fact(age=MATCH.age), 
          TEST(lambda age: age > 65))
    def rule_8(self):
        self.declare(Fact(risk="Medium"))
        print("[Rule 8 Fired] Low maximum heart rate in elderly. Risk: MEDIUM")

    # Rule 9: Young and healthy BMI -> Low Risk
    @Rule(Fact(action="assess_risk"),
          Fact(age=MATCH.age), 
          TEST(lambda age: age < 40),
          Fact(bmi=MATCH.bmi), 
          TEST(lambda bmi: bmi < 25),
          Fact(smoking="No"))
    def rule_9(self):
        self.declare(Fact(risk="Low"))
        print("[Rule 9 Fired] Young age, healthy BMI, and non-smoker. Risk: LOW")

    # Rule 10: Chest pain present with moderate BP -> Medium Risk
    @Rule(Fact(action="assess_risk"),
          Fact(chest_pain=MATCH.cp), 
          TEST(lambda cp: cp == "Yes" or cp == "1"),
          Fact(blood_pressure=MATCH.bp), 
          TEST(lambda bp: bp > 130 and bp <= 140))
    def rule_10(self):
        self.declare(Fact(risk="Medium"))
        print("[Rule 10 Fired] Chest pain present with pre-hypertension. Risk: MEDIUM")

    @Rule(Fact(action="assess_risk"),
          Fact(risk=MATCH.r))
    def result(self, r):
        print(f"\nFinal Assessment: Patient is at {r.upper()} risk of heart disease.")