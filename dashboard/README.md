# AI Water Allocation Dashboard

The Flask dashboard integrates the project's water requirement prediction,
priority-based water allocation, historical and live weather data, and
fruit freshness segmentation.

## Requirements

- Python 3.13 recommended.
- Internet access for live NASA POWER weather requests.
- The project root model files must be present.
- Sufficient disk space and memory for the water model and YOLO inference.

## Installation

Run these commands from the `dashboard` directory:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

Open:

http://127.0.0.1:8000

For development and tests:

```powershell
pip install -r requirements-dev.txt
$env:PYTHONPATH = "."
python -m pytest tests -v
```

The application is configured to listen on `127.0.0.1`, port `8000`.

### GPU installation

Ultralytics installs its PyTorch dependencies. For GPU inference, install a
PyTorch build compatible with your NVIDIA driver and CUDA environment, using
the official PyTorch installation selector:

https://pytorch.org/get-started/locally/

The tested development environment used PyTorch 2.14.0+cu132 and Ultralytics
8.4.143. A CPU installation can also run inference, but will generally be
slower.

## Model and data sources

### Water requirement prediction

The dashboard uses the project's full trained model:

`../models/water_prediction/water_requirement_model.joblib`

It is loaded by `core/user_model.py`.

- Algorithm: Extra Trees Regressor
- Input features: 38
- Target: `IR_mm`
- Output unit: mm/day

The model's target is a formula-derived estimated irrigation requirement.
It is not a measurement of actual farm irrigation demand.

Reported model performance:

| Split | MAE | RMSE | R² |
|---|---:|---:|---:|
| Validation | 0.5092 | 0.7308 | 0.9641 |
| Test | 0.5319 | 0.7627 | 0.9600 |

The dashboard also uses `models/water_meta.json` for crop calendars,
location information, and feature metadata.

### Historical weather

Prepared dashboard data is stored in:

- `data/predictions.csv`
- `data/nasa_daily.csv`
- `data/summary.json`

The historical prepared-data period is 2023-01-01 through 2024-10-11.

### Latest-day weather

The latest-day mode retrieves weather from NASA POWER, identifies a recent
complete weather period, calculates reference evapotranspiration using
FAO-56, and builds the model's input features.

Live predictions require network access. If sufficient historical weather
is unavailable, the dashboard reports that a prediction cannot be produced
rather than silently inventing missing weather values.

### Fruit freshness segmentation

The dashboard uses:

`../models/computer_vision/best.pt`

The model is loaded directly by `core/vision.py` through Ultralytics.
It is a YOLO11 segmentation model with six classes:

- Fresh apples
- Fresh bananas
- Fresh oranges
- Rotten apples
- Rotten bananas
- Rotten oranges

Held-out test-set metrics:

| Metric | Box | Mask |
|---|---:|---:|
| Precision | 96.50% | 94.06% |
| Recall | 88.14% | 85.86% |
| mAP50 | 92.44% | 88.24% |
| mAP50-95 | 86.70% | 83.19% |

These results were produced by evaluating the deployed `best.pt` checkpoint
on the dataset's held-out `test` split. They are not the validation metrics
recorded during training.

The segmentation masks outline whole fruit instances. They do not isolate
individual rotten or damaged regions.

## Water allocation

The dashboard calls the project's root optimizer through
`core/allocation.py`.

Two allocation approaches are available:

1. Priority-based allocation.
2. Traditional uniform-depth allocation.

Priority thresholds are based on predicted irrigation intensity:

| Requirement | Priority |
|---|---|
| IR >= 6 mm/day | High |
| 4 <= IR < 6 mm/day | Medium |
| IR < 4 mm/day | Low |

The optimizer respects the available water budget and field requirements.

Water conversion:

`1 mm over 1 m² = 1 litre`

Required water:

`ir_mm × area_m2`

The dashboard does not claim water savings merely because allocation
strategies distribute a fixed water supply differently.

There is no configured water tariff, electricity tariff, or pumping-cost
model. Therefore, the dashboard does not calculate a fabricated irrigation
cost.

## Important limitations

- The model predicts a calculated irrigation requirement, not measured
  farm demand.
- Crop stage assumptions may be necessary when planting dates are unknown.
- Live weather depends on NASA POWER availability.
- The vision model classifies fruit condition but does not measure the
  affected rotten area.
- The allocation algorithm is a heuristic, not a mathematical guarantee
  of global optimality.
- Yield, revenue, profit, soil moisture, and pumping energy are not
  predicted by the current dashboard.

## Project structure

```text
dashboard/
    app.py
    core/
        allocation.py
        data.py
        features.py
        live.py
        user_model.py
        vision.py
        weather.py
        et0.py
        model.py
        i18n.py
        i18n_ar.py
    data/
        predictions.csv
        nasa_daily.csv
        summary.json
    models/
        water_meta.json
    templates/
    public/
        static/
    tests/
    tools/
    requirements.txt
    requirements-dev.txt
```

The trained water and vision models are stored in the project root, outside
the dashboard directory.

## Legacy tools

Some scripts in `tools/` belong to the dashboard's previous implementation.
They may reference the former NumPy forest model or ONNX image detector.

Do not run the old data-generation script to rebuild the current dashboard.
The active application uses the project's root water model, optimizer,
and YOLO segmentation weights.

## Languages

The dashboard supports English and Arabic.

- `core/i18n_ar.py` contains Arabic translations.
- The language switch preserves the other page selections.
- Arabic pages use right-to-left layout.
- `tests/test_i18n.py` checks translation coverage.
