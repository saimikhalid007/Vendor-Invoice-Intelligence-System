import pandas as pd
import joblib


MODEL_PATH = (
    "C:/Users/saimi/Vendor_Analysis/"
    "Freight Cost Prediction/models/"
    "predict_freight_model.pkl"
)


def load_model(model_path: str = MODEL_PATH):

    # Load trained freight cost prediction model

    with open(model_path, "rb") as f:

        model = joblib.load(f)

    return model


def predict_freight_cost(input_data):

    # Predict freight cost for new vendor invoices

    model = load_model()

    input_df = pd.DataFrame(input_data)

    input_df["Predicted_Freight"] = (
        model.predict(input_df).round()
    )

    return input_df


if __name__ == "__main__":

    # Example inference run (Local Testing)

    sample_data = {
        "Dollars": [18500, 9000, 3000, 2000]
    }

    prediction = predict_freight_cost(
        sample_data
    )

    print(prediction)