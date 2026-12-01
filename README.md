
# Most Important Variables
### AI-Powered Feature Importance Analyzer

An interactive data science application that combines automated machine learning, explainable AI (XAI) and generative AI to identify the most important variables behind model predictions.

## Project Overview

Understanding which variables contribute most to a predicted outcome is essential for data-driven decision-making.

This application enables users to explore feature importance without requiring programming or advanced machine learning expertise. Users can upload their own datasets, select a target variable and receive model evaluation results, interactive visualizations and AI-generated insights.

## Business Value

- Simplifies exploratory machine learning analysis.
- Identifies key predictive variables.
- Supports data-driven decision-making.
- Improves model interpretability.
- Translates technical results into accessible insights.

## Key Features

- CSV file upload and dataset preview.
- Dataset dimensions and summary metrics.
- Interactive target variable selection.
- Automatic classification or regression detection.
- Automated model training and comparison.
- Permutation Feature Importance analysis.
- Interactive visualization of the top 15 features.
- AI-generated interpretation of results.
- Session-based result persistence.
- Custom Streamlit interface and CSS styling.

## Application Architecture

```mermaid
flowchart TD
    A[CSV Upload] --> B[Target Selection]
    B --> C[Problem Type Detection]
    C --> D[Classification]
    C --> E[Regression]
    D --> F[Model Training and Evaluation]
    E --> F
    F --> G[Best Model Selection]
    G --> H[Permutation Feature Importance]
    H --> I[Interactive Visualization]
    H --> J[Generative AI Interpretation]
    I --> K[Analysis Results]
    J --> K
```

## Machine Learning Approach

The application uses PyCaret to train and compare machine learning models with three-fold cross-validation.

| Classification | Regression |
|---|---|
| Logistic Regression | Linear Regression |
| Decision Tree | Decision Tree |
| Random Forest | Random Forest |

### Evaluation Metrics

- Classification: F1 score
- Regression: Mean Absolute Error (MAE)

### Model Explainability

Permutation Feature Importance measures how model performance changes when the values of an individual feature are randomly shuffled.

Feature importance represents predictive relevance rather than causality or the direction of a relationship.

## Generative AI Integration

The application integrates OpenAI GPT-4o-mini to generate natural-language interpretations covering:

- The most important predictive features.
- Interpretation of feature importance.
- Model performance.
- Analytical limitations.
- Practical insights.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Interactive user interface |
| Pandas | Data processing |
| NumPy | Numerical computing |
| PyCaret | Automated machine learning |
| Scikit-learn | Model explainability |
| Plotly | Interactive visualizations |
| OpenAI API | Generative AI |
| CSS | Custom interface styling |
| GitHub | Version control |
| Trello | Project management |

## Getting Started

Clone the repository:

```bash
git clone https://github.com/tinymetric/most-important-variables.git
cd most-important-variables
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a local `.env` file and configure your OpenAI API key:

```env
OPENAI_API_KEY=your_api_key
```

Never commit API keys or other credentials to the repository.

Run the application:

```bash
streamlit run app.py
```

## Performance and Reproducibility

- Training datasets are limited to a random sample of 5,000 records.
- Fixed random seeds support reproducibility.
- Single-job model training improves resource stability.
- Streamlit session state preserves analysis results between reruns.

## Current Limitations

- Problem type detection is based on a heuristic.
- Model comparison is limited to three candidate algorithms.
- Feature importance does not establish causal relationships.
- AI-generated interpretations require critical evaluation.
- Feature importance is calculated on preprocessed features.

## Project Roadmap

- [ ] Extended data validation and error handling
- [ ] Intelligent target column suggestions
- [ ] Extended AI-powered recommendations
- [ ] PDF report export
- [ ] Comprehensive automated testing

## Project Status

Active development.

Developed as part of a Data Science and AI training program, with a focus on automated machine learning, model interpretability and practical AI integration.
