# Heart Health Dashboard

Federal Urdu University of Arts, Science and Technology

Course: Programming for AI  
Instructor: Ms. Izza Yaqoob  
Assignment 2

Heart Health Dashboard is the implementation of Assignment 2 for the
Programming for AI course. The project proposes heart-disease risk prediction
using the public Cleveland Heart Disease dataset.

## Features

- Separate login and sign-up interfaces
- SQLite-backed account registration
- PBKDF2-SHA256 password hashing with a unique random salt
- Input validation for usernames and passwords
- Interactive overview using clearly labeled generated demo records
- Public UCI Cleveland dataset preview and visualizations
- Rule-based prediction demonstration
- Navigation restricted to authenticated users

## Dataset

The application uses the Cleveland processed Heart Disease dataset from the
UCI Machine Learning Repository:

https://archive.ics.uci.edu/dataset/45/heart+disease

The original 303 records contain 13 features and a target value from 0 to 4.
The current dashboard uses the dataset for EDA preparation and interface
demonstration. Final machine-learning preprocessing and evaluation can be
implemented in the next project stage.

## Important note

The overview uses fictional sample records. The prediction page uses example
rules, not a trained machine-learning model. Neither output is suitable for
medical diagnosis or real patient decisions.

## Run on Windows

Use Python 3.10 or newer. In PowerShell, open this project folder and run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation, run the commands below in Command Prompt after
creating the environment:

```bat
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
streamlit run app.py
```

The app opens in a browser. Create an account on the Sign up tab, then log in.
Accounts are stored in the local `users.db` SQLite database. Passwords are
salted and hashed; the plain-text password is not stored.

## Main files

- `app.py` - Streamlit entry point and dashboard pages.
- `database.py` - SQLite setup and password/account functions.
- `data_utils.py` - Dataset loading and generated demo data.
- `requirements.txt` - Python packages needed to run the app.
- `users.db` - Created locally the first time the app runs; do not upload it.
- `dataset.csv` - Public Cleveland Heart Disease dataset.
- `Heart Disease Prediction.ipynb` - Existing exploratory notebook.

## Project scope

The assignment's initial stage allows dummy data and simulated predictions.
The prediction page intentionally uses example rules rather than a trained
clinical model. Real model training can be added later after using a verified
public dataset and an appropriate evaluation process.
