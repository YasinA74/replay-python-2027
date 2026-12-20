from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from model_utils import get_splits, make_model, predict_digit

st.set_page_config(page_title="RePlay Digit Recognizer", layout="centered")
st.title("RePlay Digit Recognizer")
st.caption("Explore the predictions of a locally trained Python model.")

@st.cache_resource
def load():
    s = get_splits()
    model = make_model().fit(s["X_train"], s["y_train"])
    return s, model

s, model = load()
index = st.slider("Choose a validation sample", 0, len(s["y_val"]) - 1, 0)
image = s["X_val"][index]
pred, probs = predict_digit(model, image)
fig, ax = plt.subplots(figsize=(3, 3))
ax.imshow(image.reshape(8,8), cmap="gray", vmin=0, vmax=16)
ax.axis("off")
st.pyplot(fig)
plt.close(fig)
a, b = st.columns(2)
a.metric("Prediction", pred)
b.metric("Actual digit", int(s["y_val"][index]))
st.write("The prediction matches the label." if pred == s["y_val"][index] else "The prediction is incorrect.")
st.subheader("Estimated class probabilities")
st.bar_chart(pd.Series(probs, name="Probability").rename_axis("Digit"))
st.caption(f"Largest estimated probability: {max(probs.values()):.1%}")
st.warning("Educational demonstration. The model was trained on preprocessed 8×8 digit images. Its probability estimates are not guarantees, and it has not been validated on real-world photographs or documents.")
