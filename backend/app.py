from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from tensorflow import keras
import numpy as np
from PIL import Image
import io
import pickle

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

IMG_SIZE = 224

model = keras.models.load_model("dog_breed_model.keras")

with open("label_classes.pkl", "rb") as f:
    class_names = pickle.load(f)


def preprocess_image(image_bytes):
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img = img.resize((IMG_SIZE, IMG_SIZE))
    img = np.array(img).astype("float32") / 255.0
    img = np.expand_dims(img, axis=0)
    return img


@app.get("/")
def home():
    return {"message": "Dog Breed Classifier API is running"}


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    image_bytes = await file.read()
    img = preprocess_image(image_bytes)

    pred = model.predict(img)[0]
    pred_class = int(np.argmax(pred))
    predicted_breed = class_names[pred_class]
    confidence = float(pred[pred_class])

    top5_idx = np.argsort(pred)[::-1][:5]
    top5 = [
        {
            "breed": class_names[int(i)],
            "prob": float(pred[i])
        }
        for i in top5_idx
    ]

    return {
        "predicted_breed": predicted_breed,
        "confidence": confidence,
        "top5": top5
    }