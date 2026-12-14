import argparse
from pathlib import Path
import joblib
import pandas as pd

parser = argparse.ArgumentParser(description="Predict Iris flower species")
parser.add_argument("--sepal-length", type=float, required=True)
parser.add_argument("--sepal-width", type=float, required=True)
parser.add_argument("--petal-length", type=float, required=True)
parser.add_argument("--petal-width", type=float, required=True)
args = parser.parse_args()

saved_data = joblib.load(Path("models/iris_pipeline.joblib"))
model = saved_data["pipeline"]
flower_names = saved_data["target_names"]

new_flower = pd.DataFrame(
    [
        {
            "sepal length (cm)": args.sepal_length,
            "sepal width (cm)": args.sepal_width,
            "petal length (cm)": args.petal_length,
            "petal width (cm)": args.petal_width,
        }
    ]
)

guess_index = model.predict(new_flower)[0]
predicted_name = flower_names[guess_index]

print("Predicted flower species:", predicted_name)