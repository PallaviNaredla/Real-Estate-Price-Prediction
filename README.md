# Real Estate Price Prediction System

A Django-based machine learning web application that estimates real estate prices using property-related inputs. The project combines data processing, a trained prediction model, and a web interface to make price estimation accessible to users.

## Key Features

- Predicts estimated property prices from user-provided property details
- Uses a machine learning model for price estimation
- Provides a web interface for submitting property information and viewing predictions
- Supports budget-based recommendations for identifying potentially affordable locations, if enabled in the current implementation

## Technology Stack

| Area | Technologies |
|---|---|
| Programming language | Python |
| Web framework | Django |
| Machine learning | Scikit-learn |
| Data processing | Pandas, NumPy |
| Frontend | HTML, CSS, JavaScript |
| Model storage | Pickle (if used by the current model implementation) |

## How It Works

1. Property data is loaded and prepared for model development.
2. Data preprocessing is performed to make the input suitable for machine learning.
3. A trained model is loaded by the Django application.
4. Users submit property details through the web interface.
5. The application processes the input and displays the estimated property price.

## Getting Started

### Prerequisites

- Python 3
- pip
- Git

### Clone the Repository

```bash
git clone https://github.com/PallaviNaredla/real-estate-price-prediction.git
cd real-estate-price-prediction
```

If your repository uses a different name, replace the URL and directory name with the correct values.

### Create and Activate a Virtual Environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

macOS/Linux:

```bash
source venv/bin/activate
```

### Install Dependencies

If the repository contains a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

Otherwise, install the packages listed in the project's dependency configuration.

### Run the Django Application

From the directory containing `manage.py`:

```bash
python manage.py migrate
python manage.py runserver
```

Open the local development URL shown in the terminal, typically:

```text
http://127.0.0.1:8000/
```

## Model and Dataset

- Keep the dataset and trained model in the locations expected by the application.
- Document the dataset source and any usage conditions here.
- If the trained model is not included in the repository, explain how to obtain or generate it.
- Do not commit large datasets or sensitive files without checking repository and licensing requirements.

## Project Structure

Update this example to match the actual files in your repository:

```text
real-estate-price-prediction/
├── manage.py
├── project_config/
├── prediction_app/
├── templates/
├── static/
├── model/
├── requirements.txt
└── README.md
```

## Future Enhancements

- Add model evaluation metrics and validation details
- Improve input validation and error handling
- Add automated tests for prediction workflows
- Deploy the application to a hosting platform

## Author

**Pallavi Naredla**

- GitHub: [PallaviNaredla](https://github.com/PallaviNaredla)
- LinkedIn: [Pallavi Naredla](https://linkedin.com/in/pallavi-naredla-179929253)
- Email: pallavinaredla2505@gmail.com
