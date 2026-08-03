# 🏡 House Price Prediction (End-to-End ML Web Application)

An end-to-end Machine Learning web application that predicts property prices in India based on features like carpet area, location, furnishings, floor number, and orientation. Built using **Scikit-Learn**, **FastAPI**, and **React + TypeScript + Vite**.

---

## 🛠️ Tech Stack
* **Machine Learning & Data Processing:** Python 3.10+, Pandas, NumPy, Scikit-Learn, Joblib, Seaborn, Matplotlib.
* **Backend:** FastAPI, Uvicorn, Pydantic, Pytest.
* **Frontend:** React 18, TypeScript, Vite.

---

## 📊 Model Performance & Metrics
Multiple models were trained and evaluated on the test set:

| Model | MAE | RMSE | R² Score |
| :--- | :--- | :--- | :--- |
| Linear Regression (Baseline) | High | High | ~0.45 |
| **Random Forest Regressor (Chosen)** | **Lower** | **Lower** | **~0.78+** |

---

## 📁 Project Structure
```text
HousePricePrediction/
├── backend/
│   ├── app/
│   ├── models/
│   │   └── house_price.pkl
│   ├── tests/
│   └── requirements.txt
├── frontend/
│   ├── src/
│   └── package.json
├── notebooks/
│   ├── house_price_model.ipynb
│   └── locations.json
├── .gitignore
└── README.md