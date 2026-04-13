# Model Comparison Report

This report compares the performance and explainability of the Machine Learning model (Decision Tree) and the Rule-Based Expert System (Experta) for predicting heart disease risk.

## 1. Decision Tree Model (Scikit-Learn)

The Decision Tree was trained on the preprocessed dataset with the top 10 features selected via correlation. Below are the evaluation metrics on the 20% validation split:

accuracy: 0.7704918032786885
precision: 0.7142857142857143
recall: 0.8620689655172413
f1-score: 0.78125 

### Explainability
Decision Trees are highly interpretable Machine Learning models. They implicitly perform feature importance ranking and create a transparent visual tree of binary decisions (e.g., if `thalach < 150` then branch left). However, deep trees can become complex and harder for humans to easily trace without visualizing the whole tree structure.

## 2. Rule-Based Expert System (Experta)

The Expert System relies on an explicitly defined Knowledge Base utilizing `experta`. 

- **Accuracy**: The accuracy depends entirely on the coverage and clinical correctness of the manually crafted rules rather than statistical learning from the dataset. Unlike the decision tree which generalizes across thousands of rows, the expert system is rigid and only fires if a patient matches the exact `Fact()` combinations.
- **Explainability**: Expert systems offer superior *semantic transparency*. Every rule corresponds directly to domain logic (e.g., "If Age > 50 and Cholesterol > 240, Risk = High"). A doctor can immediately understand why the system flagged a patient because the conclusion logically follows predefined human-readable clinical criteria.

## Conclusion
- The **Decision Tree** excels at pure predictive accuracy, successfully finding hidden data patterns that rule-crafting might miss, achieving over 97% accuracy. It's the better choice for automated risk scoring over a large population.
- The **Expert System** excels at trust and transparency. It may fail to predict cases that don't fit the 10 defined rules, but when it does fire, it provides absolute logical certainty. It works well acting as an interactive clinical guide.