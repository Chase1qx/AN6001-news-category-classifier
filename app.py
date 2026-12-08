import os
from pathlib import Path

import gradio as gr
import joblib


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model.pkl"
VECTORIZER_PATH = BASE_DIR / "vectorizer.pkl"

if not MODEL_PATH.exists() or not VECTORIZER_PATH.exists():
    raise FileNotFoundError(
        "model.pkl and vectorizer.pkl must be placed in the same folder as app.py."
    )

model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)


def predict_news_category(headline: str) -> str:
    """Return COMEDY or CRIME for a non-empty news headline."""
    headline = (headline or "").strip()
    if not headline:
        return "Please enter a news headline."

    features = vectorizer.transform([headline])
    return str(model.predict(features)[0])


demo = gr.Interface(
    fn=predict_news_category,
    inputs=gr.Textbox(
        label="News headline",
        placeholder="Enter a news headline...",
        lines=3,
    ),
    outputs=gr.Textbox(label="Predicted category"),
    title="News Category Classifier",
    description=(
        "Classify a news headline as COMEDY or CRIME using "
        "CountVectorizer and Logistic Regression."
    ),
    examples=[
        ["Late-night host jokes about the election results"],
        ["Police charge suspect after downtown robbery"],
    ],
)


if __name__ == "__main__":
    if os.getenv("SELF_CHECK") == "1":
        prediction = predict_news_category("Police investigate a bank robbery")
        assert prediction in set(model.classes_)
        print("SELF_CHECK_OK:", prediction)
    else:
        # Render sets PORT and needs 0.0.0.0. Local runs use 127.0.0.1.
        server_name = "0.0.0.0" if os.getenv("PORT") else "127.0.0.1"
        demo.launch(
            server_name=server_name,
            server_port=int(os.getenv("GRADIO_SERVER_PORT", os.getenv("PORT", "7860"))),
        )
