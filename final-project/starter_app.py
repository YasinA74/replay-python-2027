from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import matplotlib.pyplot as plt
import streamlit as st
from model_utils import get_splits, make_model, predict_digit

st.title("RePlay digit recognizer — starter")
@st.cache_resource
def load():
    splits = get_splits()
    return splits, make_model().fit(splits["X_train"], splits["y_train"])

splits, model = load()
index = st.slider("Validation sample", 0, len(splits["y_val"]) - 1, 0)
image = splits["X_val"][index]
fig, ax = plt.subplots()
ax.imshow(image.reshape(8,8), cmap="gray", vmin=0, vmax=16)
ax.axis("off")
st.pyplot(fig)
plt.close(fig)
# TODO: use predict_digit(model, image)
# TODO: display the prediction and actual label, and plot the probabilities
# TODO: explain limitations and that results may be wrong
st.info("Complete the TODOs to turn this starter into a working prediction interface.")
