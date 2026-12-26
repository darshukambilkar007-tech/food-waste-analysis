# FOOD WASTE ANALYSIS — PROJECT REPORT

## 1. Introduction
Food waste is a concern for food-service locations such as college canteens, restaurants, hotels, hostels, and catering services. This project organizes food-preparation and food-waste records and presents them through an interactive dashboard.

## 2. Problem Statement
Food-service organizations may not have a clear, consistent view of how much food is prepared, how much is wasted, which categories contribute most to waste, and why waste occurs. Without this information, it is difficult to identify where improvements are needed.

## 3. Objectives
- Measure the quantity of food prepared and wasted.
- Calculate the percentage of prepared food that is wasted.
- Estimate the monetary value of wasted food.
- Compare waste by food category, city, source, meal type, month, and reason.
- Provide filters, charts, and downloadable records to support review.

## 4. Scope
The dashboard is designed for food-service records. It can be used with data from college canteens, restaurants, hotels, hostel messes, and catering services. The supplied data is synthetic and is only for demonstrating the application.

## 5. Technology
| Technology | Usage |
|---|---|
| Python | Programming |
| Pandas | Dataset handling and cleaning |
| NumPy | Mathematical operations |
| Matplotlib | Optional basic visualization |
| Seaborn | Optional statistical graphs |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| CSV / Excel | Dataset storage and exchange |
| MySQL (optional) | Relational database storage |

## 6. Dataset Description
The dataset contains record ID, date, city, food category, meal type, source, prepared quantity, wasted quantity, waste reason, and cost per kg. Quantities are measured in kilograms and cost is in Indian rupees.

## 7. Methodology
1. Data collection: obtain daily food preparation and leftover/waste records.
2. Data cleaning: check missing values, invalid numbers, and duplicate records.
3. Data analysis: calculate totals, waste percentage, estimated cost, and category-wise summaries.
4. Data visualization: create trend, category, reason, and location charts.
5. Dashboard development: provide filters, KPI cards, record tables, and CSV downloads.

## 8. Dashboard Components
| Component | Description |
|---|---|
| Home page | Project introduction |
| KPI cards | Prepared quantity, wasted quantity, waste percentage, estimated cost |
| Sidebar filters | Date, city, food category, source |
| Data analysis | Statistical summaries and key findings |
| Interactive graphs | Plotly charts |
| Comparison | Compare categories, reasons, and cities |
| Data table | Display filtered records |
| Download button | Download filtered CSV |
| Reports | Download analysis summary CSV |

## 9. Team Responsibilities
| Student | Responsibility | Practical Work |
|---|---|---|
| Student 1 | Data Collection | Find dataset, collect and prepare CSV |
| Student 2 | Data Cleaning | Missing values, duplicates, preprocessing |
| Student 3 | Data Analysis | Pandas, NumPy, GroupBy, EDA |
| Student 4 | Data Visualization | Matplotlib, Seaborn, Plotly |
| Student 5 | Dashboard Development | Streamlit, filters, reports |

## 10. Expected Outcome
The application provides a clear summary of food waste records, helps users compare patterns across categories and locations, and makes filtered records available for further analysis. Actual findings depend on the quality and completeness of the real dataset supplied by the user.

## 11. Limitations
- The included CSV is synthetic demonstration data.
- Cost is estimated from quantity wasted multiplied by the supplied cost per kg.
- The dashboard does not independently verify the accuracy of uploaded records.
- MySQL integration is optional and requires separate database setup.

## 12. Future Scope
- Connect the dashboard to a verified MySQL database.
- Add daily and weekly email reports.
- Add forecasting after collecting enough reliable historical data.
- Add donation/reuse tracking and food-safety checks.
- Deploy the dashboard online for authorized users.

## 13. Conclusion
Food Waste Analysis demonstrates how Python data tools can convert structured food-waste records into useful summaries and interactive visualizations. With reliable real-world data, the dashboard can support better planning and waste-reduction decisions.
