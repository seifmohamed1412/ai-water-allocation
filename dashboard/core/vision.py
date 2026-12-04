
"""Fruit freshness detection using the project's YOLO11 segmentation model."""

import base64
import io
import threading
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from ultralytics import YOLO


# Project root: ai-water-allocation/
MODEL_PATH = (
    Path(__file__).resolve().parents[2]
    / "models"
    / "computer_vision"
    / "best.pt"
)

SIZE = 640
CONFIDENCE = 0.25
IOU = 0.7
MAX_PIXELS = 40_000_000

LABELS = {
    "freshapples": "Fresh apple",
    "freshbanana": "Fresh banana",
    "freshoranges": "Fresh orange",
    "rottenapples": "Rotten apple",
    "rottenbanana": "Rotten banana",
    "rottenoranges": "Rotten orange",
}

_model_instance = None
_model_lock = threading.Lock()
_inference_lock = threading.Lock()


def _model():
    """Load the trained segmentation model once."""
    global _model_instance

    with _model_lock:
        if _model_instance is None:
            if not MODEL_PATH.exists():
                raise FileNotFoundError(
                    f"YOLO model not found: {MODEL_PATH}"
                )

            _model_instance = YOLO(str(MODEL_PATH))

            if _model_instance.task != "segment":
                raise ValueError(
                    "Expected a segmentation model, "
                    f"but received: {_model_instance.task}"
                )

    return _model_instance


def detect(image):
    """Return fruit detections and segmentation polygons."""

    model = _model()

    array = np.asarray(image)[:, :, ::-1].copy()

    with _inference_lock:
        results = model.predict(
            source=array,
            imgsz=SIZE,
            conf=CONFIDENCE,
            iou=IOU,
            verbose=False,
        )

    if not results:
        return []

    result = results[0]

    if result.boxes is None or len(result.boxes) == 0:
        return []

    found = []

    for index, box in enumerate(result.boxes):
        class_id = int(box.cls.item())
        confidence = float(box.conf.item())

        coordinates = box.xyxy[0].cpu().tolist()

        polygon = None

        if (
            result.masks is not None
            and index < len(result.masks.xy)
        ):
            points = result.masks.xy[index]

            if len(points) >= 3:
                polygon = [
                    [float(x), float(y)]
                    for x, y in points
                ]

        class_name = str(model.names[class_id]).lower()

        found.append({
            "class_id": class_id,
            "label": LABELS.get(
                class_name,
                class_name.replace("_", " ").title(),
            ),
            "confidence": confidence,
            "box": [float(value) for value in coordinates],
            "polygon": polygon,
        })

    return sorted(
        found,
        key=lambda detection: -detection["confidence"],
    )


def analyse(stream):
    """
    Analyse an uploaded fruit image.

    Returns:
        detections,
        annotated image as a JPEG data URI,
        original image dimensions.
    """

    try:
        source = Image.open(stream)

        if source.width * source.height > MAX_PIXELS:
            raise ValueError("image has too many pixels")

        image = ImageOps.exif_transpose(source).convert("RGB")

    except Image.DecompressionBombError as exc:
        raise ValueError("image has too many pixels") from exc

    found = detect(image)

    # Resize only the visualization, not the model input.
    view = image.copy()
    view.thumbnail((1000, 1000))

    ratio = view.width / image.width

    # Draw segmentation masks on a transparent overlay.
    overlay = Image.new("RGBA", view.size, (0, 0, 0, 0))
    mask_draw = ImageDraw.Draw(overlay)

    for detection in found:
        polygon = detection["polygon"]

        if not polygon:
            continue

        points = [
            (round(x * ratio), round(y * ratio))
            for x, y in polygon
        ]

        if len(points) < 3:
            continue

        if detection["class_id"] < 3:
            colour = (0, 109, 61)
        else:
            colour = (165, 54, 0)

        mask_draw.polygon(
            points,
            fill=(*colour, 65),
            outline=(*colour, 230),
        )

    view = Image.alpha_composite(
        view.convert("RGBA"),
        overlay,
    ).convert("RGB")

    # Draw bounding boxes and labels over the masks.
    draw = ImageDraw.Draw(view)

    width = max(round(view.width / 250), 2)

    font = ImageFont.load_default(
        size=max(round(view.width / 45), 12)
    )

    for number, detection in enumerate(found, 1):
        x1, y1, x2, y2 = [
            coordinate * ratio
            for coordinate in detection["box"]
        ]

        if detection["class_id"] < 3:
            colour = "#006d3d"
        else:
            colour = "#a53600"

        draw.rectangle(
            [x1, y1, x2, y2],
            outline=colour,
            width=width,
        )

        text = (
            f"{number}. {detection['label']} "
            f"{detection['confidence']:.0%}"
        )

        label_position = (x1 + width, y1 + width)

        area = draw.textbbox(
            label_position,
            text,
            font=font,
        )

        draw.rectangle(
            [
                area[0] - 3,
                area[1] - 3,
                area[2] + 3,
                area[3] + 3,
            ],
            fill=colour,
        )

        draw.text(
            label_position,
            text,
            fill="white",
            font=font,
        )

    buffer = io.BytesIO()

    view.save(
        buffer,
        format="JPEG",
        quality=88,
    )

    image_uri = (
        "data:image/jpeg;base64,"
        + base64.b64encode(buffer.getvalue()).decode()
    )

    return found, image_uri, image.size
