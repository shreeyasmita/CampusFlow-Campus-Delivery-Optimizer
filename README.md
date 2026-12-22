\# 🚚 CampusFlow – Campus Delivery Route Optimizer




\### Intelligent Campus Food Delivery Management System



\## Project Overview



CampusFlow is a campus food delivery management and route optimization system designed to reduce delivery distance and improve delivery efficiency.



The project combines route optimization algorithms with an interactive dashboard to visualize delivery locations, manage orders and analyze delivery performance.



\## Technologies Used



\- Python

\- Google Colab

\- Streamlit

\- Pandas

\- NumPy

\- Folium

\- Plotly

\- Matplotlib



\## Features



\- Interactive delivery dashboard

\- Campus delivery location visualization

\- Haversine distance calculation

\- Nearest Neighbour route optimization

\- Delivery order management

\- Vehicle capacity management

\- Interactive route maps

\- Delivery analytics and visualization



\## Project Structure



\- `app.py` – Streamlit application

\- `notebooks/` – Google Colab implementation

\- `data/` – Dataset files

\- `screenshots/` – Application screenshots



\## How to Run Locally



Clone the repository:



```bash

git clone YOUR\_REPOSITORY\_URL

```



Install dependencies:



```bash

pip install -r requirements.txt

```



Run the application:



```bash

streamlit run app.py

```



\## Route Optimization



The project uses:



1\. Haversine Formula – Calculates geographical distance between delivery locations.

2\. Nearest Neighbour Algorithm – Determines a feasible delivery visiting sequence based on the nearest unvisited location.



\## Expected Outcome



The system aims to reduce delivery distance, improve route efficiency and provide a visual representation of optimized campus delivery routes.



\## Author



Shreeyasmita Patro



Roll Number: 202457092



NIST University


## Surge static demo

The static demonstration is deployed at https://campusflow-campus-delivery-demo.surge.sh.
It mirrors the dashboard, order management, route optimization, analytics, settings,
and CSV exports. Since Surge serves static files, changes to orders and vehicle
settings are saved only in the current browser and are not shared with other visitors.
Use `streamlit run app.py` for the full Python application with its original behavior.

