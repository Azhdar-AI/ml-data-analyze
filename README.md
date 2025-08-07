# Machine Learning Dataset Analyzer

This is a professional platform to analyze machine learning datasets. It's a web-based application that allows users to upload a CSV file and get a basic data analysis report.

## Features

*   Upload a dataset in CSV format.
*   View the head of the dataset.
*   See column data types.
*   Check for missing values.
*   Get descriptive statistics for numerical columns.
*   View value counts for categorical columns.
*   See visualizations (histograms and bar charts) for the columns.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd ml-data-analyzer
    ```

2.  **Install the dependencies:**
    It's recommended to use a virtual environment.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```

## How to Run

Once the dependencies are installed, you can run the Flask application:

```bash
python app/app.py
```

The application will be available at `http://127.0.0.1:5000`.

## How to Use

1.  Open your web browser and navigate to `http://127.0.0.1:5000`.
2.  You will see a file upload form. Click "Choose File" and select a CSV file from your local machine.
3.  Click "Upload and Analyze".
4.  The application will process the file and display a detailed analysis report, including tables and plots.
