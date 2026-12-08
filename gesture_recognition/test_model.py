
import os

os.environ["TF_USE_LEGACY_KERAS"] = "1"

import argparse
from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image, ImageOps
from tensorflow.keras.layers import DepthwiseConv2D


class CompatibleDepthwiseConv2D(DepthwiseConv2D):
    def __init__(self, *args, **kwargs):
        kwargs.pop("groups", None)
        super().__init__(*args, **kwargs)


def read_labels(path: Path) -> list[str]:
    labels = []
    for expected_index, line in enumerate(path.read_text(encoding="utf-8").splitlines()):
        parts = line.strip().split(maxsplit=1)
        if len(parts) != 2 or not parts[0].isdigit() or not parts[1].strip():
            raise ValueError(f"Invalid label on line {expected_index + 1}: {line!r}")
        if int(parts[0]) != expected_index:
            raise ValueError(
                f"Expected label index {expected_index} on line "
                f"{expected_index + 1}, got {parts[0]}"
            )
        labels.append(parts[1].strip())
    return labels


parser = argparse.ArgumentParser(description="Load the gesture model and predict an image.")
parser.add_argument("image", type=Path, help="Path to a test image")
image_path = parser.parse_args().image
if not image_path.is_file():
    raise FileNotFoundError(f"Test image not found: {image_path}")

project_root = Path(__file__).resolve().parent
labels = read_labels(project_root / "model" / "labels.txt")
model = tf.keras.models.load_model(
    project_root / "model" / "keras_model.h5",
    custom_objects={
        "DepthwiseConv2D": CompatibleDepthwiseConv2D
    },
    compile=False
)

expected_input_shape = (None, 224, 224, 3)
if model.input_shape != expected_input_shape:
    raise ValueError(f"Unexpected model input shape: {model.input_shape}")
if model.output_shape != (None, len(labels)):
    raise ValueError(
        f"Model output shape {model.output_shape} does not match "
        f"{len(labels)} labels"
    )

image = Image.open(image_path).convert("RGB")
image = ImageOps.fit(image, (224, 224), method=Image.Resampling.LANCZOS)
batch = np.asarray(image, dtype=np.float32) / 127.5 - 1.0
scores = model.predict(batch[np.newaxis, ...], verbose=0)[0]
predicted_index = int(np.argmax(scores))

print("Модель успішно завантажена!")
print("Вхідна форма:", model.input_shape)
print("Вихідна форма:", model.output_shape)
print("Кількість міток:", len(labels))
print("Прогноз:", labels[predicted_index])
print("Оцінка:", float(scores[predicted_index]))

