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
| MAE | 0.5319 |
| RMSE | 0.7627 |
| R² | 0.9600 |

### Prediction Target — `IR_mm`

The target variable used by the water requirement prediction model is `IR_mm`, representing the **estimated daily irrigation requirement in millimeters per day (mm/day)**.

It is a formula-derived estimate based on the FAO-56 crop evapotranspiration methodology and the dataset's effective rainfall assumption. It is not a directly measured value of irrigation water applied or actual farm water demand.

The calculation follows these equations:

1. **Crop evapotranspiration:**

   `ETc = Kc × ET0`

2. **Effective rainfall:**

   `rain_eff = 0.8 × rain_mm` when rainfall is at least 5 mm; otherwise, `rain_eff = 0`.

3. **Estimated irrigation requirement:**

   `IR_mm = max(ETc - rain_eff, 0)`

Where:
- `ET0` is reference evapotranspiration.
- `Kc` is the crop coefficient.
- `ETc` is crop evapotranspiration.
- `rain_eff` is effective rainfall.

**Important limitation:** `IR_mm` represents an estimated irrigation requirement derived from a calculation, not actual irrigation measurements collected from farms. Consequently, the model evaluates its ability to predict this calculated estimate, rather than its ability to reproduce measured real-world irrigation demand.

All reported model performance metrics should therefore be interpreted in relation to this formula-derived target.

### 2. Computer Vision

The computer vision component uses a YOLO-based instance segmentation model to detect individual fruits, identify their type, and classify their condition as fresh or rotten.

The model supports six classes:
- Fresh apples
- Fresh bananas
- Fresh oranges
- Rotten apples
- Rotten bananas
- Rotten oranges

**Segmentation scope:** The model outlines the entire fruit instance rather than isolating specific rotten or damaged regions. Its purpose is fruit-level condition classification, not defect localization or measurement of the affected area.

### 3. Irrigation Optimization

The optimization module takes the ML-predicted water requirements and decides how much water each field should receive given a limited supply.

**Approach — Priority-Based Allocation:**

Each field is assigned a priority based on its irrigation intensity (IR mm/day). Fields with a higher requirement per unit area are served first. When the total budget is insufficient to meet all requirements, the remaining fields share the leftover water proportionally.

Priority levels:

| IR mm/day | Priority |
|---|---|
| ≥ 6 | High |
| 4 <= IR < 6 | Medium |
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
- Priority level

The Flask dashboard integrates the prediction and allocation modules directly. No water-price or pumping-cost estimate is configured.


### Benchmark Comparisons (Traditional vs. Optimized)

The project compares two irrigation water allocation strategies using the same predicted field water requirements and available water budget.

** Traditional Uniform Allocation (Baseline)**
- Distributes water at an equal irrigation depth (mm) per unit area across fields.
- Caps each field's allocation at its predicted water requirement.
- Redistributes remaining water among fields that have not reached their requirements.

### Priority-Based Irrigation Allocation

The project uses a priority-based heuristic algorithm to distribute available irrigation water among agricultural fields.

The algorithm:
- Ranks fields according to their predicted irrigation requirements.
- Prioritizes fields with higher predicted water demand.
- Allocates available water while respecting each field's predicted requirement.
- Distributes remaining water proportionally when the remaining budget cannot fully satisfy all outstanding requirements.

This approach is a heuristic allocation strategy, not a Linear Programming (LP) solver. It does not guarantee a globally optimal allocation.

The project also compares this strategy against a traditional uniform-allocation baseline.

**Evaluation:**
- Water allocated to each field (litres).
- Field requirement fulfilment (%).
- Total water allocated and remaining water deficit.
- Allocation distribution across fields.

Both strategies use the same input fields, predictions, and available water budget. Therefore, the comparison focuses on how water is distributed rather than claiming that one strategy necessarily reduces total water requirements.

The uniform strategy is a simplified baseline and should not be interpreted as a validated description of traditional irrigation practices in Egypt.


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
