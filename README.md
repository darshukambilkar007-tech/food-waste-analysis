# Food Waste Analysis

A beginner-friendly Python data analysis project with an interactive Streamlit dashboard.

## Features
- CSV dataset with food prepared and food wasted quantities
- Data validation and cleaning (invalid/missing numeric rows are removed)
- KPI cards: food prepared, food wasted, waste percentage, estimated waste cost
- Filters: date range, city, food category, and source
- Interactive Plotly charts: monthly trend, food category, waste reason, and city
- Key findings and practical suggestions
- Filtered data and analysis-summary CSV downloads
- Optional upload of your own CSV

## Technology used
Python, Pandas, NumPy, Plotly, Streamlit, CSV/Excel-compatible data.
Matplotlib and Seaborn are listed for additional visual analysis exercises.
MySQL is optional and a starter schema is provided in `database/schema.sql`.

## Run on Windows
1. Install Python 3.10 or newer from https://www.python.org/downloads/
2. During installation, tick **Add Python to PATH**.
3. Extract this ZIP file.
4. Open the extracted `Food_Waste_Analysis_Project` folder.
5. Click the address bar in File Explorer, type `cmd`, and press Enter.
6. Create a virtual environment:
   `python -m venv .venv`
7. Activate it:
   `.venv\Scripts\activate`
8. Install packages:
   `python -m pip install -r requirements.txt`
9. Start the dashboard:
   `python -m streamlit run app.py`
10. The dashboard opens in your browser. If it does not, open the local URL printed in Command Prompt (usually http://localhost:8501).

## Dataset columns
- `record_id`: unique row number
- `date`: date of the record (YYYY-MM-DD)
- `city`: location
- `food_category`: type of food
- `meal_type`: breakfast/lunch/dinner/snacks
- `source`: canteen, restaurant, hotel, mess, or catering service
- `quantity_prepared_kg`: quantity prepared in kg
- `quantity_wasted_kg`: quantity wasted in kg
- `reason`: recorded reason for waste
- `cost_per_kg_inr`: estimated cost per kg in INR

## Use your own data
Upload a CSV from the dashboard sidebar. Keep the required column names listed above. The included dataset is synthetic demo data; replace it with real collected records for an actual study.

## Suggested team responsibilities (5 students)
1. Data Collection — find/collect records and prepare CSV.
2. Data Cleaning — handle missing values, duplicates, and preprocessing.
3. Data Analysis — Pandas, NumPy, groupby, and exploratory data analysis.
4. Data Visualization — charts and visual storytelling.
5. Dashboard Development — Streamlit, filters, and downloadable reports.

## Project objective
Analyze the amount, cost, category, location, and reasons for food waste to help kitchens and food-service organizations identify reduction opportunities.

## Limitations
The included sample records are generated for demonstration only. Results and recommendations from them are not real-world findings. Collect verified data before drawing factual conclusions.
