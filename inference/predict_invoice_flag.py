import joblib
import pandas as pd


MODEL_PATH = (
    "C:/Users/saimi/Vendor_Analysis/"
    "Invoice Flagging/models/predict_flag_invoice.pkl"
)


def load_model(model_path: str = MODEL_PATH):

    # Load trained classifier model
    with open(model_path, "rb") as f:
        model = joblib.load(f)

    return model


def predict_invoice_flag(input_data):

    model = load_model()

    input_df = pd.DataFrame(input_data)

    input_df["Predicted_Flag"] = model.predict(input_df)

    return input_df


if __name__ == "__main__":

    # Example inference run (Local Testing)

    sample_data = {
        "invoice_quantity": [100],
        "invoice_dollars": [18500],
        "Freight": [500],
        "total_item_quantity": [95],
        "total_item_dollars": [18490]
    }

    prediction = predict_invoice_flag(sample_data)

    print(prediction)