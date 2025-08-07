import pandas as pd
import matplotlib.pyplot as plt
import os

def analyze_dataset(filepath):
    """
    Performs a basic analysis of a dataset from a CSV file.

    Args:
        filepath (str): The path to the CSV file.

    Returns:
        dict: A dictionary containing the analysis results.
    """
    df = pd.read_csv(filepath)

    # Get basic info
    head = df.head().to_html()
    dtypes = df.dtypes.to_frame('Data Type').to_html()
    missing_values = df.isnull().sum().to_frame('Missing Values').to_html()

    # Get descriptive statistics for numerical columns
    numerical_stats = df.describe().to_html()

    # Get value counts for categorical columns
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns
    categorical_stats = {}
    for col in categorical_cols:
        categorical_stats[col] = df[col].value_counts().to_frame('Counts').to_html()

    analysis_results = {
        'head': head,
        'dtypes': dtypes,
        'missing_values': missing_values,
        'numerical_stats': numerical_stats,
        'categorical_stats': categorical_stats,
        'plots': {}
    }

    # Generate and save plots
    static_folder = os.path.join(os.path.dirname(__file__), 'static')

    # Histograms for numerical columns
    numerical_cols = df.select_dtypes(include=['number']).columns
    for col in numerical_cols:
        plt.figure()
        df[col].hist()
        plt.title(f'Histogram of {col}')
        plot_path = os.path.join(static_folder, f'{col}_hist.png')
        plt.savefig(plot_path)
        plt.close()
        analysis_results['plots'][f'{col}_hist'] = f'static/{col}_hist.png'

    # Bar charts for categorical columns
    for col in categorical_cols:
        plt.figure()
        df[col].value_counts().plot(kind='bar')
        plt.title(f'Bar Chart of {col}')
        plt.tight_layout()
        plot_path = os.path.join(static_folder, f'{col}_bar.png')
        plt.savefig(plot_path)
        plt.close()
        analysis_results['plots'][f'{col}_bar'] = f'static/{col}_bar.png'

    return analysis_results
