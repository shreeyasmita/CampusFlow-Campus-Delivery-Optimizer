# CampusFlow — Campus Delivery Route Optimizer

CampusFlow is a campus food-delivery planning dashboard. It visualizes campus
stops, manages delivery orders, estimates delivery times, and groups orders into
vehicle-capacity-aware routes using a Nearest Neighbour heuristic.

## Live demo

- **Static Surge demo:** https://campusflow-campus-delivery-demo.surge.sh
- **Full Streamlit app:** deploy this repository to
  [Streamlit Community Cloud](https://share.streamlit.io/deploy?repository=shreeyasmita/CampusFlow-Campus-Delivery-Optimizer&branch=main&mainModule=app.py)
  with `app.py` as the entry point.

> **About the Surge demo:** Surge hosts static files, not Python applications.
> The demo reproduces the dashboard, maps, route calculations, analytics,
> settings, and CSV downloads in the browser. Order and vehicle-setting changes
> are saved in that visitor's browser only; they are not shared with other
> visitors. Use the Streamlit app for the Python version.

## Features

- Delivery overview with order, item, trip, distance, and timeliness metrics
- Campus stop and route maps
- Order creation, search, deletion, and CSV export
- Nearest Neighbour route planning with vehicle-capacity constraints
- Estimated arrival times and deadline status for each delivery stop
- Route, delivery, and fleet-utilization analytics
- Campus-location register and data exports
- Adjustable vehicle capacity and average travel speed

## Run the Streamlit app locally

### Requirements

- Python
- Git

### Setup

Clone the repository and enter its folder:

```bash
git clone https://github.com/shreeyasmita/CampusFlow-Campus-Delivery-Optimizer.git
cd CampusFlow-Campus-Delivery-Optimizer
```

Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source .venv/bin/activate
```

Install the requirements and start Streamlit:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit prints the local URL when the app starts (usually
http://localhost:8501).

## Data files

The Streamlit app reads `campus_locations.csv` and `orders.csv` from `data/`.
The folder also includes the precomputed `delivery_summary.csv`:

- `campus_locations.csv` — campus stop names and latitude/longitude coordinates
- `orders.csv` — order ID, location ID, quantity, and delivery deadline
- `delivery_summary.csv` — precomputed delivery summary data

The location IDs in `orders.csv` refer to the zero-based row positions in
`campus_locations.csv`.

## Route-planning approach

The app calculates great-circle distances between coordinates with the
Haversine formula. It then groups orders by delivery location and repeatedly
selects the nearest remaining stop that fits within the configured vehicle
capacity. Estimated arrival times use the configured average delivery speed
and are compared with each stop's deadline.

The Nearest Neighbour method is a heuristic: it produces a practical route
sequence, but does not guarantee a globally shortest route.

## Project structure

```text
CampusDelivery/
├── app.py
├── requirements.txt
├── data/
│   ├── campus_locations.csv
│   ├── delivery_summary.csv
│   └── orders.csv
├── deploy/
│   ├── CNAME
│   └── index.html
└── notebooks/
    └── Campus_Canteen_Delivery_Route_Planning.ipynb
```

## Update the Surge demo

After installing Node.js and signing in to Surge with `npx surge login`, publish
the static site from the repository root:

```bash
npx surge --project deploy --domain campusflow-campus-delivery-demo.surge.sh
```

## Technology

- Python and Streamlit
- Pandas and NumPy
- Folium and Streamlit-Folium
- Plotly
- HTML, CSS, JavaScript, Leaflet, and Plotly.js for the static demo

## Author

**Shreeyasmita Patro**

Roll number: 202457092

NIST University
