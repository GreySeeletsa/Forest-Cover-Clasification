# Forest Cover Type Classification

A machine learning web application that predicts forest cover types based on environmental and geographical features

## Overview

This project uses a Random Forest classifier to predict the type of forest cover based on various features such as elevation, slope, aspect, distance to hydrology, and more. The model was trained on the Covertype dataset from UCI Machine Learning Repository.

## Features

The model predicts 7 types of forest cover:
1. Spruce/Fir
2. Lodgepole Pine
3. Ponderosa Pine
4. Cottonwood/Willow
5. Aspen
6. Douglas-fir
7. Krummholz

## Input Features

| Feature | Description |
|---------|-------------|
| Elevation | Elevation in meters |
| Aspect | Aspect in degrees (0-360) |
| Slope | Slope in degrees |
| Horizontal Distance To Hydrology | Distance to nearest water source (horizontal) |
| Vertical Distance To Hydrology | Distance to nearest water source (vertical) |
| Horizontal Distance To Roadways | Distance to nearest roadway |
| Hillshade 9am | Hillshade index at 9am |
| Hillshade Noon | Hillshade index at noon |
| Hillshade 3pm | Hillshade index at 3pm |
| Horizontal Distance To Fire Points | Distance to nearest fire point |
| Wilderness Area | Binary indicators for 4 wilderness areas |
| Soil Type | Binary indicators for 40 soil types |

## Project Structure

```
Forest Type CoverClassification/
├── app.py                 # Flask web application
├── index.html             # Web interface for predictions
├── forest_cover.pkl       # Trained Random Forest model
├── Forest_CoverType.ipynb # Model training notebook
└── README.md              
└──templates
    ├── index.html
```

## Installation

1. Install the required dependencies:
```bash
pip install flask numpy scikit-learn joblib xgboost pandas matplotlib seaborn
```

2. Run the Flask application:
```bash
python app.py
```

3. Open your browser and navigate to:
```
http://127.0.0.1:5000
```

## Usage

1. Enter the elevation, aspect, and slope values in the web interface.
2. Click the "Predict" button.
3. The predicted forest cover type will be displayed on the page.

## Model Details

- **Algorithm**: Random Forest Classifier
- **Number of Estimators**: 200
- **Training Data**: 80% of the Covertype dataset
- **Test Data**: 20% of the Covertype dataset

## API Endpoint

The model can also be accessed via a REST API:

**Endpoint**: `POST /predict`

**Request Body**:
```json
{
  "elevation": 2000,
  "aspect": 180,
  "slope": 10
}
```

**Response**:
```json
{
  "cover_type": 2
}
```

## License

This project is for educational purposes.

