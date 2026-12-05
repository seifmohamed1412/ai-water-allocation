# AI Water Allocation

An agricultural decision-support project combining machine learning, computer vision, and rule-based water allocation. The project includes a Flask dashboard that integrates irrigation requirement prediction, water allocation comparisons, weather data, and fruit freshness analysis.

## Overview

The application provides two main capabilities:

1. **Irrigation decision support:** Estimates daily irrigation requirements for configured fields, then distributes a limited water budget using a priority-based allocation strategy. It also provides a traditional uniform-allocation baseline for comparison.
2. **Fruit freshness analysis:** Uses an object detection and instance segmentation model to identify apples, bananas, and oranges and classify each detected fruit as fresh or rotten.

The dashboard supports English and Arabic.

## Application workflow

### 1. Irrigation requirement prediction

The dashboard uses the trained Extra Trees Regressor stored at:

`models/water_prediction/water_requirement_model.joblib`

The model has 38 input features and predicts `IR_mm`, expressed in millimeters per day.

The dashboard supports prepared historical data and a latest-weather workflow:

- **Historical mode:** Uses the prepared dashboard data covering January 1, 2023, through October 11, 2024.
- **Latest-day mode:** Retrieves recent weather data from NASA POWER, identifies a sufficiently complete weather period, calculates reference evapotranspiration using the FAO-56 methodology, and constructs the model input features.

Live weather requests require an internet connection and depend on NASA POWER data availability.

#### Understanding the prediction target

`IR_mm` is a formula-derived estimate, not a direct measurement of water applied on a farm or actual farm water demand.

The underlying target is calculated using:

- Crop evapotranspiration: `ETc = Kc × ET0`
- Effective rainfall: `rain_eff = 0.8 × rain_mm` when rainfall is at least 5 mm; otherwise, `0`.
- Estimated irrigation requirement: `IR_mm = max(ETc - rain_eff, 0)`

Model performance therefore measures how well the model predicts this calculated target.

#### Water prediction performance

| Dataset split | MAE | RMSE | R² |
|---|---:|---:|---:|
| Validation | 0.5092 | 0.7308 | 0.9641 |
| Test | 0.5319 | 0.7627 | 0.9600 |

All errors are in mm/day.

### 2. Water allocation and optimization

The dashboard integrates the project's irrigation allocation module.

It provides two allocation strategies:

**Priority-Based Allocation**

- Assigns each field a priority according to its predicted irrigation intensity.
- Gives higher priority to fields with greater predicted requirements per unit area.
- Respects the available water budget and each field's calculated requirement.
- Uses weighted progressive filling to distribute available water according to field priority. High-, medium-, and low-priority fields receive weights of 3, 2, and 1, respectively. Allocations are capped at each field's predicted requirement.

Priority thresholds:

| Predicted requirement | Priority |
|---|---|
| 6 mm/day or higher | High |
| 4 mm/day or higher, but below 6 | Medium |
| Below 4 mm/day | Low |

**Traditional Uniform Allocation (Baseline)**

Distributes water at an equal irrigation depth across fields, while respecting each field's predicted requirement and redistributing available water when possible.

Both strategies use the same predicted requirements and available water budget. Their comparison evaluates how water is distributed and how much of each field's requirement is fulfilled.

The priority-based method is a heuristic, not a Linear Programming solver, and does not guarantee a globally optimal allocation.

#### Water calculation

The conversion used by the application is:

`1 mm over 1 m² = 1 litre`

Therefore:

`Required water (litres) = IR_mm × field area (m²)`

The allocation results include field-level water allocation, requirement fulfilment, and remaining water deficit.

The optimizer supports predefined water availability scenarios and custom water budgets.

### 3. Fruit freshness computer vision

The application uses a YOLO11 instance segmentation model stored at:

`models/computer_vision/best.pt`

The model recognizes six classes:

- Fresh apple
- Rotten apple
- Fresh banana
- Rotten banana
- Fresh orange
- Rotten orange

It detects individual fruit instances and classifies their condition.

**Important limitation:** Segmentation masks outline the whole fruit instance. They do not isolate or measure the specific rotten or damaged regions.

#### Held-out test-set performance

| Metric | Bounding boxes | Segmentation masks |
|---|---:|---:|
| Precision | 96.50% | 94.06% |
| Recall | 88.14% | 85.86% |
| mAP50 | 92.44% | 88.24% |
| mAP50-95 | 86.70% | 83.19% |

These results are from evaluation of the deployed `best.pt` checkpoint on the held-out test split.

## Dashboard

The Flask application is located in `dashboard/`.

It includes pages for:

- Home and application overview
- Field configuration and irrigation inputs
- Water allocation results
- CSV export of irrigation plans
- Allocation strategy comparison
- CSV export of comparison results
- Economics information
- Fruit image analysis
- Model evaluation
- About and project information

The dashboard uses URL-based inputs rather than a persistent database or user-account system. Field and location inputs are supplied through the application workflow.

**Economic-analysis limitation:** The optimizer includes configurable pumping-cost estimation for electric, diesel, and gravity-based water supply, with optional water purchase costs. However, the current configuration defaults to an unknown water source and has no configured tariffs or pumping parameters. Consequently, actual EGP cost estimates are unavailable by default.

## Important limitations

The current application:

- Predicts a formula-derived irrigation estimate, not measured farm water demand.
- Depends on available weather data for latest-day predictions.
- May need crop-stage assumptions when planting dates are unavailable.
- Uses a heuristic allocation method rather than a globally optimal mathematical solver.
- Does not currently predict crop yield, revenue, profit, soil moisture, or pumping energy.
- Classifies fruit condition but does not localize or quantify individual rotten regions.
- Does not establish that one allocation strategy reduces total water requirements; comparisons use the same available water budget.

## Repository structure

```text
ai-water-allocation/
│
├── data/
│   ├── raw/
│   └── processed/
│       └── irrigation/
│
├── docs/
│   └── datasets/
│
├── models/
│   ├── computer_vision/
│   │   └── best.pt
│   └── water_prediction/
│       └── water_requirement_model.joblib
│
├── reports/
│   ├── computer_vision/
│   └── results/
│
├── src/
│   ├── computer_vision/
│   └── water_prediction/
│       ├── train.py
│       ├── predict.py
│       └── optimize.py
│
├── dashboard/
│   ├── app.py
│   ├── core/
│   ├── data/
│   ├── models/
│   ├── templates/
│   ├── public/
│   ├── tests/
│   ├── requirements.txt
│   └── README.md
│
├── requirements.txt
└── README.md
```

The trained models are stored in the project root and are used by the dashboard. Large model and image assets are managed with Git LFS.

## Installation and running the dashboard

### Requirements

- Python 3.13 recommended for the dashboard.
- Git and Git LFS.
- Internet access for latest-day NASA POWER weather requests.
- Sufficient disk space and memory for the model files and inference workloads.

### 1. Clone the repository

```powershell
git clone https://github.com/seifmohamed1412/ai-water-allocation.git
cd ai-water-allocation
git lfs install
git lfs pull
```

Git LFS is required to retrieve the large model and image assets.

### 2. Create the dashboard environment

Run these commands from the project root:

```powershell
cd dashboard
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Start the application

```powershell
python app.py
```

Open the dashboard at:

`http://127.0.0.1:8000`

For dashboard-specific setup, testing instructions, model details, and additional limitations, see [`dashboard/README.md`](dashboard/README.md).

## Development and model components

The root project environment contains the data-processing, model-training, prediction, optimization, and computer-vision development components.

The dashboard has its own dependency file and environment. Keep the two environments separate.

### Water prediction

Train the water requirement model:

```powershell
python src/water_prediction/train.py
```

Run predictions:

```powershell
python src/water_prediction/predict.py --input <path_to_csv> --output <path_to_output>
```

### Irrigation optimization

Run the optimizer using its default input file:

```powershell
python src/water_prediction/optimize.py
```

Or provide a custom water budget in litres:

```powershell
python src/water_prediction/optimize.py --budget 1500
```

### Computer vision

The computer vision training and evaluation notebook is located at:

`src/computer_vision/computer_vision.ipynb`

The trained YOLO weights and evaluation reports are included in the repository.

## Technologies

- Python
- Flask
- Pandas and NumPy
- Scikit-learn
- Extra Trees Regressor
- Ultralytics YOLO11
- PyTorch
- OpenCV
- Pillow
- NASA POWER weather data
- FAO-56 reference evapotranspiration methodology
- Matplotlib and Seaborn
- Jupyter Notebook

## Team contributions

| Team member | Responsibility |
|---|---|
| Ahmed Hamdy | Data collection and preparation |
| Saeed | Computer vision |
| Seif | Water requirement prediction |
| Ahmed Youssef | Irrigation optimization |
| Ziad Desoky | Dashboard development |

---

Developed as a collaborative AI and machine learning project.
