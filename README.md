# DARE - Deluxe Data Challenge I

This repository contains the data and example code for the DARE Deluxe Data
Challenge I.

---

<figure>
<img src="assets/soil-moisture-gauges.jpeg" alt="Aerial imaging of a rural area, with variable density vegetation, visible roads and two clusters of overlaid blue markers." width="1768px">
</figure>

---

## Table of Contents

- [Data](#data)
- [Getting Started](#getting-started)
- [Glossary](#glossary)
- [Quality Assurance](#quality-assurance)
- [Acknowledgements](#acknowledgements)
- [References](#references)

## Data

Data were prepared using the Jupyter notebook
`pipeline_python/00_Data_Preprocessing.ipynb`. We will be using the files:

`data/daily_train_x_data.csv`\
`data/daily_train_y_data.csv`\
`data/daily_test_x_data.csv`\
`data/daily_test_y_data.csv`

## Getting Started

### Challenge

The challenge should be attempted using either...

- Python Jupyter notebook `pipeline_python/01_Data_Challenge.ipynb`
  or
- R Markdown file `pipeline_R/01_Data_Challenge.Rmd`.

Those files have code for...

- Loading data.
- Scaling data.
- Splitting data into train/validation/test partitions.
- Example model training via simple linear regression and a neural network.
- Evaluating and plotting model performance.

Your task: develop a better model for prediction.

Predictive model performance will be assessed with
[BSS, MAE, R<sup>2</sup> and RMSE](#glossary) metrics.

### Visual Studio Code on Windows

For those tackling the challenge with Python in Visual Studio Code on Windows,
you may want to create a Python virtual environment for the challenge.

<details>
<summary>Creating a Python Virtual Environment</summary>

<br>

If you have the Python Launcher for Windows, you can create a Python virtual
environment, for your default Python installation, from the Visual Studio Code
terminal via:

    py -m venv .venv

Using the virtual environment name `.venv` is considered best practice.
Alternatively, if you have more than one Python installation, you can create a
version-specific virtual environment. E.g., for Python 3.15:

    py -3.15 -m venv .venv

</details>

<details>
<summary>Linking a Python Virtual Environment to Visual Studio Code</summary>

<br>

Once a Python virtual environment has been created, it should be linked to
Visual Studio Code.

1. Press `Ctrl + Shift + P` to open the Visual Studio Code Command Palette.

2. Type or select **Python: Select Interpreter**.

3. Select the newly created virtual environment from the drop-down list.

</details>

<details>
<summary>Windows Command Line Python Package Management</summary>

<br>

Useful Windows 11 command line syntax to use pip for Python package management
is given below. These commands assume a) Python is on the Windows PATH b) a
Python virtual environment has been linked to Visual Studio Code, as discussed
above and c) execution from the Visual Studio Code terminal.

All package management examples below use `python -m pip` rather than `pip`
directly. This ensures package operations are performed against the Python
interpreter currently selected in Visual Studio Code.

Checking the currently selected Python version:

    python --version

Checking if pip is installed:

    python -m pip --version

Updating pip:

    python -m pip install --upgrade pip

Checking if a Python package is installed, e.g., numpy:

    python -m pip show numpy

Showing all Python packages pip has installed:

    python -m pip list

Installing a Python package, e.g., numpy:

    python -m pip install numpy

Installing a Python package at a specific version, e.g., numpy 2.5.5:

    python -m pip install numpy==2.5.5

Updating an installed Python package to a specific version, e.g., numpy 2.5.5:

    python -m pip install --force-reinstall numpy==2.5.5

Uninstalling a Python package, e.g., numpy:

    python -m pip uninstall numpy

Installing dependencies listed in `requirements.txt`:

    python -m pip install -r requirements.txt

</details>

## Glossary

### Model Prediction Performance Metrics

| Acronym                                     | Definition                                                 | Notes                                                                                                                                                                                                                                                              |
| :------------------------------------------ | :--------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| BSS<br>&nbsp;<br>&nbsp;                     | Brier Skill Score<br>&nbsp;<br>&nbsp;                      | Higher is better. Range: &minus;&infin; to 1.<br>&nbsp;&nbsp;&nbsp;Dimensionless (it has no units).<br>&nbsp;&nbsp;&nbsp;Quantifies how much a probability model outperforms a baseline.                                                                           |
| MAE<br>&nbsp;<br>&nbsp;                     | Mean Absolute Error<br>&nbsp;<br>&nbsp;                    | Lower is better. Range: 0 to &infin;.<br>&nbsp;&nbsp;&nbsp;Same units as the dependent variable(s).<br>&nbsp;&nbsp;&nbsp;Quantifies the mean size of model errors.                                                                                                 |
| R<sup>2</sup><br>&nbsp;<br>&nbsp;<br>&nbsp; | Coefficient of Determination<br>&nbsp;<br>&nbsp;<br>&nbsp; | Higher is better. Range: 0 to 1.&ast;<br>&nbsp;&nbsp;&nbsp;Dimensionless (it has no units).<br>&nbsp;&nbsp;&nbsp;Quantifies how well a model explains variance in the dependent variable(s).<br>&nbsp;&nbsp;&nbsp;&ast;Exotic scenarios can yield negative values. |
| RMSE<br>&nbsp;<br>&nbsp;                    | Root Mean Squared Error<br>&nbsp;<br>&nbsp;                | Lower is better. Range: 0 to &infin;.<br>&nbsp;&nbsp;&nbsp;Same units as the dependent variable(s), unlike vanilla MSE.<br>&nbsp;&nbsp;&nbsp;Like MAE, but heavily penalises large errors.                                                                         |

## Quality Assurance

The repository code was tested in the following environment.

<details>
<summary>Windows Test Environment</summary>

<br>

| Type            | Component          | Version                                   |
| :-------------- | :----------------- | :---------------------------------------- |
| Platform        | Operating system   | Windows 11, 26H2 (OS Build 26300.10253)   |
| &quot;          | Python             | See [.python-version](.python-version).   |
| &quot;          | R                  | 4.6.2                                     |
| &quot;          | RStudio            | 2026.11.0 (Build 203)                     |
| &quot;          | Visual Studio Code | 1.151.0                                   |
| &quot;          | pip                | 26.3.1                                    |
| Python packages | -                  | See [requirements.txt](requirements.txt). |

</details>

## Acknowledgements

Google Gemini [[1](#references)] and Microsoft Copilot [[2](#references)] were
used as assistive tools for selected code commenting, debugging, linting,
modernisation and robustness improvements. All other repository code, logic and
architecture were created by the authors, Joshua Simmons and Travis Stenborg.

This work was supported by the Australian Research Council Training Centre in
Data Analytics for Resources and Environments (project ICI9010031).

## References

1. _Google Gemini_. (Large language model, September 2026 release). Google.
   [Online]. Available: [google.com](https://www.google.com/).

2. _Microsoft Copilot_. (2026). Microsoft. Accessed: 10&ndash;16 December 2026.
   [AI model output, Microsoft Copilot application (cloud-based service)]
   Available:
   [Download the Microsoft Copilot app](https://www.microsoft.com/en-us/copilot/download-copilot-app).
