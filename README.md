# AI Water Allocation

An AI-powered smart irrigation system designed to help farmers make better irrigation decisions using machine learning and computer vision.

## Overview

Agriculture consumes a significant amount of freshwater, making efficient irrigation an important challenge. Traditional irrigation practices may lead to water waste or insufficient watering.

**AI Water Allocation** aims to address this challenge by combining machine learning, computer vision, and irrigation optimization to support data-driven agricultural decisions.

The system is designed to analyze agricultural data, estimate crop water requirements, identify crop conditions, and support optimized irrigation planning.

## Project Objectives

- Predict crop water requirements using machine learning.
- Analyze crop images using computer vision.
- Optimize irrigation schedules and water allocation.
- Provide useful insights through a unified system.

## System Architecture

The project consists of several interconnected components:

1. **Data Preparation:** Collecting and preparing agricultural, soil, irrigation, and image datasets.
2. **Computer Vision:** Analyzing crop images to identify fresh and rotten produce.
3. **Water Requirement Prediction:** Estimating irrigation requirements using machine learning.
4. **Irrigation Optimization:** Using prediction outputs to support efficient irrigation planning.
5. **Dashboard and Economic Analysis:** Presenting results and relevant agricultural insights.

## Machine Learning Components

### 1. Water Requirement Prediction

An Extra Trees Regressor was selected to predict irrigation requirements.

- Target variable: `IR_mm`
- Prediction unit: mm/day
- Input features: 38
- Training samples: 58,700
- Validation samples: 8,490
- Test samples: 16,520

**Test performance:**

| Metric | Result |
|---|---:|
| MAE | 0.5312 |
| RMSE | 0.7618 |
| R² | 0.9601 |

The model was also compared against a previous-day baseline and achieved lower MAE and RMSE.

**Important:** The target values are derived from the dataset's irrigation calculation methodology. These results measure how well the model reproduces those targets; they do not independently establish real-world water savings or field accuracy.

### 2. Computer Vision

The computer vision component uses YOLO to analyze fruit images and distinguish between fresh and rotten produce.

The repository includes:
- Training, validation, and testing images.
- Corresponding image labels.
- Trained model weights.
- Training metrics and evaluation visualizations.

### 3. Irrigation Optimization

The optimization module takes the ML-predicted water requirements and decides how much water each field should receive given a limited supply.

**Approach — Priority-Based Allocation:**

Each field is assigned a priority based on its irrigation intensity (IR mm/day). Fields with a higher requirement per unit area are served first. When the total budget is insufficient to meet all requirements, the remaining fields share the leftover water proportionally.

Priority levels:

| IR mm/day | Priority |
|---|---|
| ≥ 6 | High |
| 4 – 6 | Medium |
| < 4 | Low |

**Conversion:** 1 mm of water over 1 m² equals 1 litre. Required litres per field = `ir_mm × area_m2`.

**Scenarios:**

| Scenario | Budget |
|---|---|
| full | 100% of total requirements |
| normal | 80% of total requirements |
| drought | 50% of total requirements |

**Output per field:**

- Water allocated (litres)
- Fulfilment percentage
- Scheduled irrigation time
- Estimated cost (EGP)
- Priority level

Results are exported as a JSON report to `reports/results/` for use by the dashboard component.

**Benchmark Comparisons (Traditional vs. Optimized):**

For dashboard and economic analysis, the project includes comparative evaluations (`optimization_comparison_<scenario>.json`):
- **Traditional:** Baseline uniform water distribution without optimization.
- **Optimized:** Allocation prioritized by crop water requirements.
- **Metrics Tracked:** Water saved (L / %), cost delta (EGP), and yield fulfilment percentage.

## Repository Structure

```text
ai-water-allocation/
│
├── data/
│   ├── raw/
│   │   ├── computer_vision/
│   │   └── crop_recommendation/
│   │
│   └── processed/
│       └── irrigation/
│
├── docs/
│   └── datasets/
│
├── models/
│   ├── computer_vision/
│   └── water_requirement_model.joblib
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
├── requirements.txt
└── README.md
```

## Datasets

The project currently includes:

- **Irrigation Dataset:** Processed agricultural data used for water requirement prediction.
- **Crop Recommendation Dataset:** Crop-related and soil suitability data.
- **Fruits Fresh and Rotten Dataset:** Labeled fruit images used for computer vision training.

Dataset documentation is available in `docs/datasets/`.

## Installation

Clone the repository:

```bash
git clone <REPOSITORY_URL>
cd ai-water-allocation
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

### Water Requirement Prediction

Train the model:

```bash
python src/water_prediction/train.py
```

Run predictions on new data:

```bash
python src/water_prediction/predict.py --input <path_to_csv> --output <path_to_output>
```

### Irrigation Optimization

Run the optimizer with a predefined scenario:

```bash
python src/water_prediction/optimize.py --scenario normal
python src/water_prediction/optimize.py --scenario drought
```

Or specify a custom water budget in litres:

```bash
python src/water_prediction/optimize.py --budget 1500
```

### Computer Vision

Open the notebook:

```text
src/computer_vision/computer_vision.ipynb
```

Run it using Jupyter Notebook or JupyterLab.

The trained YOLO weights are available under `models/computer_vision/`.

## Team Contributions

| Team Member | Responsibility |
|---|---|
| Ahmed Hamdy | Data collection and preparation |
| Saeed | Computer vision |
| Seif | Water requirement prediction |
| Ahmed Youssef | Irrigation optimization |
| Ziad Desoky | Dashboard and economic analysis |

## Project Status

The repository currently contains the irrigation prediction implementation, computer vision training artifacts, datasets, and supporting documentation. Other system components are being integrated.

## Technologies

- Python
- Pandas and NumPy
- Scikit-learn
- YOLO / Ultralytics
- PyTorch
- OpenCV
- Matplotlib and Seaborn
- Jupyter Notebook

---

Developed as a collaborative AI and machine learning project.
