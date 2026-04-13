import pandas as pd
from sklearn.preprocessing import MinMaxScaler
import joblib
import os

def clean_data(df):
    """Handle missing values by dropping them."""
    return df.dropna()

def scale_data(df, cols, scaler_path):
    """Normalize numerical features using MinMaxScaler and save the scaler."""
    scaler = MinMaxScaler()
    df[cols] = scaler.fit_transform(df[cols])
    joblib.dump(scaler, scaler_path)
    print(f"Scaler saved to {scaler_path}")
    return df

def encode_categorical(df, categorical_cols):
    """Encode categorical variables using One-Hot Encoding."""
    return pd.get_dummies(df, columns=categorical_cols, drop_first=True)

def feature_selection(df, target_col='target', k=10):
    """Select the top features based on absolute correlation with the target."""
    corr_matrix = df.corr()
    target_corr = corr_matrix[target_col].abs().sort_values(ascending=False)
    
    # Select top k features (excluding the target itself)
    top_features = target_corr.index[1:k+1].tolist()
    print(f"Top {k} selected features: {top_features}")
    
    # Return dataframe with only top features + target
    selected_cols = top_features + [target_col]
    return df[selected_cols]

if __name__ == "__main__":
    # Define paths
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw_data_path = os.path.join(base_dir, 'data', 'raw_data.csv')
    cleaned_data_path = os.path.join(base_dir, 'data', 'cleaned_data.csv')
    scaler_path = os.path.join(base_dir, 'ml_model', 'scaler.pkl')
    
    # Ensure ml_model dir exists
    os.makedirs(os.path.dirname(scaler_path), exist_ok=True)
    
    # Load data
    print("Loading raw data...")
    df = pd.read_csv(raw_data_path)
    
    # 1. Clean missing values
    df = clean_data(df)
    
    # Define columns
    numerical_cols = ['age', 'trestbps', 'chol', 'thalach', 'oldpeak']
    categorical_cols = ['cp', 'restecg', 'slope', 'ca', 'thal'] 
    
    # 2. Encode categorical variables
    print("Encoding categorical variables...")
    df = encode_categorical(df, categorical_cols)
    
    # 3. Normalize data
    print("Normalizing numerical data...")
    df = scale_data(df, numerical_cols, scaler_path)
    
    # 4. Feature selection
    print("Performing feature selection...")
    df = feature_selection(df, target_col='target', k=10)
    
    # 5. Save cleaned data
    df.to_csv(cleaned_data_path, index=False)
    print(f"Cleaned data saved to {cleaned_data_path}")