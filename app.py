import math
from pathlib import Path

import folium
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from streamlit_folium import st_folium


# =========================================================
# CAMPUSFLOW — PREMIUM CAMPUS DELIVERY MANAGEMENT
# =========================================================

st.set_page_config(
    page_title="CampusFlow | Delivery Control Center",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"

# ------------------------- THEME --------------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

    :root {
        --bg: #101214;
        --panel: #191c20;
        --panel-2: #202429;
        --line: #30363d;
        --text: #f3f4f6;
        --muted: #9ca3af;
        --orange: #ff922e;
        --green: #29c779;
        --red: #ff6262;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at 80% 0%, #25201a 0%, #101214 38%);
        color: var(--text);
    }

    [data-testid="stHeader"] { background: rgba(16,18,20,0.92); }
    [data-testid="stToolbar"] { right: 1rem; }
    [data-testid="stMain"] { background: transparent; }
    [data-testid="stMain"] .block-container {
        max-width: 1600px;
        padding-top: 1.5rem;
        padding-bottom: 2.5rem;
    }

    [data-testid="stSidebar"] {
        background: #15181b;
        border-right: 1px solid #2b3035;
    }
    [data-testid="stSidebar"] * { color: #e5e7eb; }
    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        padding: 0.55rem 0.65rem;
        border-radius: 9px;
    }

    h1, h2, h3, h4, p, label { color: var(--text); }
    h1 { font-size: 2rem !important; font-weight: 800 !important; }
    h2 { font-size: 1.35rem !important; font-weight: 700 !important; }
    h3 { font-size: 1.05rem !important; font-weight: 700 !important; }

    .brand {
        font-size: 1.55rem;
        font-weight: 800;
        letter-spacing: -0.5px;
        color: #fff;
        padding: 0.3rem 0 0.15rem 0;
    }
    .brand span { color: var(--orange); }
    .side-caption {
        color: #8d969f;
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 1.5px;
        margin-bottom: 1.4rem;
    }
    .topline {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 1rem;
        padding: 0.15rem 0 1.2rem 0;
        border-bottom: 1px solid var(--line);
        margin-bottom: 1.4rem;
    }
    .eyebrow {
        color: var(--orange);
        text-transform: uppercase;
        font-size: 0.68rem;
        letter-spacing: 1.7px;
        font-weight: 800;
        margin-bottom: 0.25rem;
    }
    .page-title {
        font-size: 1.8rem;
        font-weight: 800;
        color: #fff;
        letter-spacing: -0.7px;
    }
    .page-subtitle { color: var(--muted); font-size: 0.88rem; }
    .online-pill {
        display: inline-block;
        background: rgba(41,199,121,0.13);
        color: #55e39b;
        border: 1px solid rgba(41,199,121,0.35);
        border-radius: 30px;
        padding: 0.55rem 0.9rem;
        font-size: 0.78rem;
        font-weight: 700;
        white-space: nowrap;
    }

    .metric-card {
        background: linear-gradient(145deg, #202429, #191c20);
        border: 1px solid #30363d;
        border-radius: 15px;
        padding: 1rem 1.1rem;
        min-height: 118px;
        box-shadow: 0 8px 22px rgba(0,0,0,0.12);
    }
    .metric-label {
        color: #a5adb6;
        font-size: 0.78rem;
        font-weight: 600;
        margin-bottom: 0.55rem;
    }
    .metric-value {
        color: #fff;
        font-size: 1.8rem;
        line-height: 1.1;
        font-weight: 800;
    }
    .metric-note { color: #8b949e; font-size: 0.72rem; margin-top: 0.45rem; }
    .metric-icon { float: right; font-size: 1.25rem; }

    .panel {
        background: #191c20;
        border: 1px solid #30363d;
        border-radius: 15px;
        padding: 1rem 1.1rem;
        margin-bottom: 1rem;
    }
    .panel-title {
        color: #f3f4f6;
        font-size: 1rem;
        font-weight: 700;
        margin-bottom: 0.15rem;
    }
    .panel-subtitle { color: #8e98a2; font-size: 0.75rem; margin-bottom: 0.8rem; }
    .status {
        display: inline-block;
        border-radius: 30px;
        padding: 0.22rem 0.55rem;
        font-size: 0.68rem;
        font-weight: 700;
    }
    .status-green { background: rgba(41,199,121,.15); color: #58e49d; }
    .status-orange { background: rgba(255,146,46,.15); color: #ffad5c; }
    .status-red { background: rgba(255,98,98,.15); color: #ff8585; }

    [data-testid="stMetric"] {
        background: #202429;
        border: 1px solid #30363d;
        border-radius: 14px;
        padding: 0.8rem 1rem;
    }
    [data-testid="stMetricLabel"] { color: #a5adb6 !important; }
    [data-testid="stMetricValue"] { color: #fff !important; }
    [data-testid="stMetricDelta"] { color: #55d995 !important; }

    .stButton > button, .stDownloadButton > button, button[kind="primary"] {
        background: var(--orange) !important;
        color: #17191c !important;
        border: 0 !important;
        border-radius: 9px !important;
        font-weight: 800 !important;
        min-height: 2.6rem;
    }
    .stButton > button:hover, .stDownloadButton > button:hover {
        background: #ffad5c !important;
        color: #111 !important;
        border: 0 !important;
    }
    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input,
    [data-testid="stSelectbox"] div[data-baseweb="select"] > div,
    [data-testid="stTextArea"] textarea {
        background: #22272c !important;
        color: #f3f4f6 !important;
        border-color: #3a424a !important;
        border-radius: 8px !important;
    }
    [data-testid="stDataFrame"] {
        border: 1px solid #30363d;
        border-radius: 10px;
        overflow: hidden;
    }
    [data-testid="stExpander"] {
        background: #191c20;
        border: 1px solid #30363d;
        border-radius: 12px;
    }
    [data-testid="stExpander"] summary { color: #f3f4f6 !important; }
    [data-testid="stAlert"] { border-radius: 10px; }
    hr { border-color: #30363d !important; }
    footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------------------- DATA ---------------------------

@st.cache_data
def load_data():
    campus_file = DATA_DIR / "campus_locations.csv"
    orders_file = DATA_DIR / "orders.csv"
    if not campus_file.exists() or not orders_file.exists():
        raise FileNotFoundError(
            "Place campus_locations.csv and orders.csv inside the data folder."
        )
    return pd.read_csv(campus_file), pd.read_csv(orders_file)


try:
    campus, original_orders = load_data()
except Exception as exc:
    st.error(f"Could not load project data: {exc}")
    st.info("Expected structure: CampusDelivery/app.py and CampusDelivery/data/*.csv")
    st.stop()

required_campus = {"latitude", "longitude", "location"}
required_orders = {"order_id", "location_id", "quantity", "deadline_minutes"}

if not required_campus.issubset(campus.columns):
    st.error(f"campus_locations.csv must contain: {', '.join(sorted(required_campus))}")
    st.stop()
if not required_orders.issubset(original_orders.columns):
    st.error(f"orders.csv must contain: {', '.join(sorted(required_orders))}")
    st.stop()

for col in ["latitude", "longitude"]:
    campus[col] = pd.to_numeric(campus[col], errors="coerce")
for col in ["location_id", "quantity", "deadline_minutes"]:
    original_orders[col] = pd.to_numeric(original_orders[col], errors="coerce")

if campus[["latitude", "longitude"]].isna().any().any():
    st.error("Campus coordinates contain invalid values.")
    st.stop()
if original_orders[list(required_orders - {"order_id"})].isna().any().any():
    st.error("Orders contain invalid numeric values.")
    st.stop()

campus = campus.reset_index(drop=True)
original_orders["location_id"] = original_orders["location_id"].astype(int)
original_orders["quantity"] = original_orders["quantity"].astype(int)
original_orders["deadline_minutes"] = original_orders["deadline_minutes"].astype(float)

if not original_orders["location_id"].between(0, len(campus) - 1).all():
    st.error("One or more order location_id values do not match the campus locations.")
    st.stop()
if (original_orders["quantity"] <= 0).any() or (original_orders["deadline_minutes"] <= 0).any():
    st.error("Order quantities and deadlines must be positive.")
    st.stop()

if "orders" not in st.session_state:
    st.session_state.orders = original_orders.copy()
if "last_map_click" not in st.session_state:
    st.session_state.last_map_click = None

orders = st.session_state.orders.copy()

# --------------------- ALGORITHMS -------------------------

def haversine(lat1, lon1, lat2, lon2):
    """Calculate great-circle distance between two coordinates in kilometres."""
    radius = 6371.0
    lat1, lon1, lat2, lon2 = map(
        math.radians, [lat1, lon1, lat2, lon2]
    )
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    )
    return radius * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


n_locations = len(campus)
distance_matrix = np.zeros((n_locations, n_locations))
for i in range(n_locations):
    for j in range(n_locations):
        distance_matrix[i, j] = haversine(
            campus.loc[i, "latitude"], campus.loc[i, "longitude"],
            campus.loc[j, "latitude"], campus.loc[j, "longitude"]
        )


def optimize_routes(orders_df, capacity, speed, start=0):
    """Capacity-constrained Nearest Neighbour route planning."""
    if orders_df.empty:
        return []

    grouped = (
        orders_df.groupby("location_id")
        .agg(total_quantity=("quantity", "sum"),
             deadline=("deadline_minutes", "min"),
             order_count=("order_id", "count"))
        .reset_index()
    )

    if (grouped["total_quantity"] > capacity).any():
        too_large = grouped[grouped["total_quantity"] > capacity]
        names = [
            str(campus.loc[int(row.location_id), "location"])
            for row in too_large.itertuples()
        ]
        raise ValueError(
            "A single location has more food items than the vehicle capacity: "
            + ", ".join(names)
            + ". Increase capacity or reduce those orders."
        )

    remaining = grouped.copy()
    trips = []

    while not remaining.empty:
        current = start
        load = 0
        elapsed = 0.0
        route = [start]
        deliveries = []

        while True:
            candidates = remaining[
                remaining["total_quantity"] + load <= capacity
            ]
            if candidates.empty:
                break

            next_location = min(
                candidates["location_id"].astype(int),
                key=lambda loc: distance_matrix[current, loc],
            )
            row = candidates[candidates["location_id"] == next_location].iloc[0]

            distance = distance_matrix[current, next_location]
            elapsed += (distance / speed) * 60
            arrival = elapsed
            deadline = float(row["deadline"])
            quantity = int(row["total_quantity"])
            is_late = arrival > deadline

            load += quantity
            route.append(next_location)
            deliveries.append({
                "Location": campus.loc[next_location, "location"],
                "Orders": int(row["order_count"]),
                "Food Items": quantity,
                "Arrival (min)": round(arrival, 1),
                "Deadline (min)": round(deadline, 1),
                "Status": "Late" if is_late else "On Time",
            })

            current = next_location
            remaining = remaining[remaining["location_id"] != next_location]

        route.append(start)
        return_distance = distance_matrix[current, start]
        elapsed += (return_distance / speed) * 60
        total_distance = sum(
            distance_matrix[route[k], route[k + 1]]
            for k in range(len(route) - 1)
        )

        trips.append({
            "route": route,
            "load": load,
            "distance": float(total_distance),
            "duration": float(elapsed),
            "deliveries": deliveries,
        })

    return trips


# ---------------------- SIDEBAR ----------------------------

st.sidebar.markdown(
    '<div class="brand">🚚 Campus<span>Flow</span></div>',
    unsafe_allow_html=True,
)
st.sidebar.markdown(
    '<div class="side-caption">CAMPUS DELIVERY CONTROL CENTER</div>',
    unsafe_allow_html=True,
)
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "WORKSPACE",
    [
        "Overview",
        "Order Management",
        "Route Optimization",
        "Analytics",
        "Settings",
    ],
    format_func=lambda x: {
        "Overview": "⌂   Dashboard",
        "Order Management": "▣   Order Management",
        "Route Optimization": "⌖   Route Optimization",
        "Analytics": "▥   Analytics",
        "Settings": "⚙   Settings",
    }[x],
)

st.sidebar.markdown("---")
st.sidebar.markdown("**VEHICLE CONFIGURATION**")
capacity = st.sidebar.number_input(
    "Vehicle capacity (food items)", min_value=1, max_value=1000, value=10, step=1
)
speed = st.sidebar.slider(
    "Average delivery speed (km/h)", min_value=5, max_value=60, value=15
)
st.sidebar.markdown("---")
st.sidebar.caption("CampusFlow v2.0 • Route planning prototype")

# ------------------- ROUTE CALCULATIONS --------------------

try:
    trips = optimize_routes(orders, int(capacity), int(speed))
except ValueError as exc:
    st.error(str(exc))
    st.stop()

total_orders = len(orders)
total_food = int(orders["quantity"].sum()) if not orders.empty else 0
total_locations = int(orders["location_id"].nunique()) if not orders.empty else 0
total_trips = len(trips)
total_distance = sum(t["distance"] for t in trips)
all_deliveries = [d for trip in trips for d in trip["deliveries"]]
late_count = sum(d["Status"] == "Late" for d in all_deliveries)
on_time_count = len(all_deliveries) - late_count
on_time_rate = on_time_count / len(all_deliveries) * 100 if all_deliveries else 0
total_duration = sum(t["duration"] for t in trips)

# ---------------------- COMMON UI --------------------------

def page_header(title, subtitle):
    st.markdown(
        f"""
        <div class="topline">
            <div>
                <div class="eyebrow">CAMPUSFLOW / OPERATIONS</div>
                <div class="page-title">{title}</div>
                <div class="page-subtitle">{subtitle}</div>
            </div>
            <div class="online-pill">● &nbsp; SYSTEM ONLINE</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_card(label, value, note, icon):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-icon">{icon}</div>
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def dark_plot(fig, height=280):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#d8dee5", family="DM Sans"),
        margin=dict(l=12, r=12, t=35, b=12),
        height=height,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
    )
    fig.update_xaxes(gridcolor="#30363d", zerolinecolor="#30363d")
    fig.update_yaxes(gridcolor="#30363d", zerolinecolor="#30363d")
    return fig


def build_delivery_map(selected_trip=None, height=520):
    center = [campus["latitude"].mean(), campus["longitude"].mean()]
    # Use Esri street tiles instead of CARTO dark_matter.
    # CARTO may return "API KEY REQUIRED" for some environments.
    fmap = folium.Map(
        location=center,
        zoom_start=16,
        tiles=None,
        control_scale=True,
    )
    folium.TileLayer(
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
        attr="Tiles © Esri — Source: Esri, TomTom, Garmin, FAO, NOAA, USGS, OpenStreetMap contributors, and the GIS User Community",
        name="Esri World Street Map",
        overlay=False,
        control=True,
        show=True,
    ).add_to(fmap)

    for idx, row in campus.iterrows():
        is_start = idx == 0
        folium.Marker(
            [row["latitude"], row["longitude"]],
            tooltip=str(row["location"]),
            popup=folium.Popup(
                f"<b>{row['location']}</b><br>Location ID: {idx}",
                max_width=220,
            ),
            icon=folium.Icon(
                color="orange" if is_start else "lightgreen",
                icon="flag" if is_start else "cutlery",
                prefix="fa",
            ),
        ).add_to(fmap)

    route_list = [selected_trip] if selected_trip is not None else trips
    palette = ["#ff922e", "#28c779", "#4da3ff", "#bd8cff", "#ff6262"]

    for i, trip in enumerate(route_list):
        coords = [
            [campus.loc[x, "latitude"], campus.loc[x, "longitude"]]
            for x in trip["route"]
        ]
        folium.PolyLine(
            coords,
            color=palette[i % len(palette)],
            weight=5,
            opacity=0.9,
            tooltip=f"Delivery trip {i + 1}",
        ).add_to(fmap)

    folium.LayerControl(collapsed=True).add_to(fmap)

    if len(campus) > 1:
        fmap.fit_bounds([
            [campus["latitude"].min(), campus["longitude"].min()],
            [campus["latitude"].max(), campus["longitude"].max()],
        ])
    return fmap


# =========================================================
# PAGE: OVERVIEW
# =========================================================

if page == "Overview":
    page_header("Delivery Overview", "A live operational snapshot of campus food deliveries")

    top = st.columns(4)
    cards = [
        ("TOTAL ORDERS", f"{total_orders}", "Orders in current queue", "📦"),
        ("FOOD ITEMS", f"{total_food}", "Items to be delivered", "🍱"),
        ("DELIVERY TRIPS", f"{total_trips}", "Vehicles / trips required", "🚚"),
        ("TOTAL DISTANCE", f"{total_distance:.2f} km", "Estimated route distance", "↗️"),
    ]
    for col, data in zip(top, cards):
        with col:
            metric_card(*data)

    st.write("")
    left, right = st.columns([1.75, 1])

    with left:
        st.markdown('<div class="panel-title">🗺️ Live delivery route map</div>', unsafe_allow_html=True)
        st.markdown('<div class="panel-subtitle">Campus stops and Nearest Neighbour optimized routes</div>', unsafe_allow_html=True)
        st_folium(
            build_delivery_map(),
            height=440,
            use_container_width=True,
            returned_objects=[],
            key="overview_map",
        )

    with right:
        st.markdown('<div class="panel-title">Today’s delivery status</div>', unsafe_allow_html=True)
        st.markdown('<div class="panel-subtitle">Calculated from the current route plan</div>', unsafe_allow_html=True)
        st.metric("On-time delivery rate", f"{on_time_rate:.1f}%")
        st.metric("On-time locations", on_time_count)
        st.metric("Late locations", late_count)
        st.metric("Campus stops", total_locations)
        st.markdown("---")
        st.markdown('<div class="panel-title">🚦 Fleet utilization</div>', unsafe_allow_html=True)
        if trips:
            utilization = min(100, (sum(t["load"] for t in trips) / (len(trips) * capacity)) * 100)
            st.progress(int(utilization), text=f"{utilization:.0f}% average planned capacity")
        else:
            st.info("Add orders to calculate fleet utilization.")

    st.write("")
    c1, c2 = st.columns([1.15, 1])
    with c1:
        st.markdown('<div class="panel-title">📋 Recent orders</div>', unsafe_allow_html=True)
        if orders.empty:
            st.info("No orders have been added yet.")
        else:
            recent = orders.tail(6).copy()
            recent["Delivery Location"] = recent["location_id"].map(
                campus["location"].to_dict()
            )
            st.dataframe(
                recent[["order_id", "Delivery Location", "quantity", "deadline_minutes"]],
                use_container_width=True,
                hide_index=True,
            )
    with c2:
        st.markdown('<div class="panel-title">📈 Trip distance comparison</div>', unsafe_allow_html=True)
        if trips:
            trip_chart = pd.DataFrame({
                "Trip": [f"Trip {i+1}" for i in range(len(trips))],
                "Distance (km)": [round(t["distance"], 3) for t in trips],
            })
            fig = px.bar(
                trip_chart, x="Trip", y="Distance (km)", text_auto=".2f",
                color_discrete_sequence=["#ff922e"],
            )
            st.plotly_chart(dark_plot(fig, 260), use_container_width=True)
        else:
            st.info("No route data available.")

# =========================================================
# PAGE: ORDER MANAGEMENT
# =========================================================

elif page == "Order Management":
    page_header("Order Management", "Create, search, review and manage canteen delivery orders")

    form_col, list_col = st.columns([0.85, 1.5], gap="large")

    with form_col:
        st.markdown('<div class="panel-title">＋ Create a delivery order</div>', unsafe_allow_html=True)
        st.markdown('<div class="panel-subtitle">Add a new campus delivery request</div>', unsafe_allow_html=True)
        location_names = campus["location"].astype(str).tolist()
        with st.form("create_order", clear_on_submit=True):
            new_id = st.text_input("Order ID", value=f"ORD-{len(orders)+1:03d}")
            selected_location = st.selectbox("Delivery location", location_names)
            qty = st.number_input("Food item quantity", min_value=1, max_value=100, value=1)
            deadline = st.number_input("Deadline (minutes)", min_value=1, max_value=240, value=30)
            submit = st.form_submit_button("＋ Add order", use_container_width=True)

        if submit:
            if not new_id.strip():
                st.error("Enter an order ID.")
            elif new_id.strip() in st.session_state.orders["order_id"].astype(str).values:
                st.error("That order ID already exists.")
            else:
                location_id = location_names.index(selected_location)
                row = pd.DataFrame([{
                    "order_id": new_id.strip(),
                    "location_id": location_id,
                    "quantity": int(qty),
                    "deadline_minutes": float(deadline),
                }])
                st.session_state.orders = pd.concat(
                    [st.session_state.orders, row], ignore_index=True
                )
                st.success("Order created.")
                st.rerun()

    with list_col:
        st.markdown('<div class="panel-title">▤ Order register</div>', unsafe_allow_html=True)
        st.markdown('<div class="panel-subtitle">Search and filter the current order queue</div>', unsafe_allow_html=True)
        search = st.text_input("Search by order ID or location", placeholder="Type to search...")
        filtered = st.session_state.orders.copy()
        filtered["Delivery Location"] = filtered["location_id"].map(campus["location"].to_dict())
        if search:
            mask = (
                filtered["order_id"].astype(str).str.contains(search, case=False, na=False)
                | filtered["Delivery Location"].astype(str).str.contains(search, case=False, na=False)
            )
            filtered = filtered[mask]
        st.dataframe(
            filtered[["order_id", "Delivery Location", "quantity", "deadline_minutes"]],
            use_container_width=True,
            hide_index=True,
            height=360,
        )

    st.write("")
    st.markdown('<div class="panel-title">Manage selected order</div>', unsafe_allow_html=True)
    if not st.session_state.orders.empty:
        selected_delete = st.selectbox(
            "Choose an order to remove",
            st.session_state.orders["order_id"].astype(str).tolist(),
        )
        b1, b2 = st.columns([1, 3])
        with b1:
            if st.button("🗑 Delete order", use_container_width=True):
                st.session_state.orders = st.session_state.orders[
                    st.session_state.orders["order_id"].astype(str) != selected_delete
                ].reset_index(drop=True)
                st.success(f"{selected_delete} removed.")
                st.rerun()
        with b2:
            st.download_button(
                "⬇ Export orders CSV",
                data=st.session_state.orders.to_csv(index=False),
                file_name="campus_orders.csv",
                mime="text/csv",
                use_container_width=True,
            )
    else:
        st.info("There are no orders to manage.")

# =========================================================
# PAGE: ROUTE OPTIMIZATION
# =========================================================

elif page == "Route Optimization":
    page_header("Route Optimization", "Capacity-aware delivery planning using the Nearest Neighbour algorithm")

    a, b, c = st.columns(3)
    a.metric("Trips required", total_trips)
    b.metric("Total route distance", f"{total_distance:.2f} km")
    c.metric("Estimated travel time", f"{total_duration:.1f} min")

    st.write("")
    if trips:
        trip_options = [f"Trip {i+1}" for i in range(len(trips))]
        selected_trip_name = st.selectbox("View route", ["All trips"] + trip_options)
        chosen = None if selected_trip_name == "All trips" else trips[trip_options.index(selected_trip_name)]

        left, right = st.columns([1.45, 1])
        with left:
            st.markdown('<div class="panel-title">🗺️ Optimized route map</div>', unsafe_allow_html=True)
            st_folium(
                build_delivery_map(chosen),
                height=500,
                use_container_width=True,
                returned_objects=[],
                key=f"route_map_{selected_trip_name}",
            )
        with right:
            shown_trips = trips if chosen is None else [chosen]
            for i, trip in enumerate(shown_trips):
                actual_index = trips.index(trip)
                with st.expander(f"🚚 Trip {actual_index+1} • {trip['distance']:.2f} km", expanded=True):
                    route_names = [
                        str(campus.loc[x, "location"]) for x in trip["route"]
                    ]
                    st.caption(" → ".join(route_names))
                    st.metric("Vehicle load", f"{trip['load']} / {capacity}")
                    st.metric("Estimated duration", f"{trip['duration']:.1f} min")
                    st.dataframe(
                        pd.DataFrame(trip["deliveries"]),
                        use_container_width=True,
                        hide_index=True,
                    )
    else:
        st.info("No delivery routes yet. Add orders in Order Management.")

    st.write("")
    st.download_button(
        "⬇ Export route summary",
        data=pd.DataFrame([
            {
                "Trip": f"Trip {i+1}",
                "Route": " -> ".join(str(campus.loc[x, "location"]) for x in t["route"]),
                "Load": t["load"],
                "Distance (km)": round(t["distance"], 3),
                "Duration (min)": round(t["duration"], 2),
            }
            for i, t in enumerate(trips)
        ]).to_csv(index=False),
        file_name="optimized_routes.csv",
        mime="text/csv",
    )

# =========================================================
# PAGE: ANALYTICS
# =========================================================

elif page == "Analytics":
    page_header("Delivery Analytics", "Understand route performance, capacity and delivery timeliness")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Orders", total_orders)
    m2.metric("Delivery stops", total_locations)
    m3.metric("On-time rate", f"{on_time_rate:.1f}%")
    m4.metric("Late stops", late_count)

    st.write("")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="panel-title">Delivery timeliness</div>', unsafe_allow_html=True)
        status_df = pd.DataFrame({
            "Status": ["On Time", "Late"],
            "Stops": [on_time_count, late_count],
        })
        if status_df["Stops"].sum():
            fig = px.pie(
                status_df, names="Status", values="Stops", hole=0.62,
                color="Status",
                color_discrete_map={"On Time": "#29c779", "Late": "#ff6262"},
            )
            st.plotly_chart(dark_plot(fig, 310), use_container_width=True)
        else:
            st.info("No delivery stops to analyze.")
    with col2:
        st.markdown('<div class="panel-title">Vehicle capacity utilization</div>', unsafe_allow_html=True)
        if trips:
            util_df = pd.DataFrame({
                "Trip": [f"Trip {i+1}" for i in range(len(trips))],
                "Food items": [t["load"] for t in trips],
            })
            fig = px.bar(
                util_df, x="Trip", y="Food items", text="Food items",
                color_discrete_sequence=["#ff922e"],
            )
            fig.add_hline(y=capacity, line_dash="dash", line_color="#29c779",
                          annotation_text="Vehicle capacity")
            st.plotly_chart(dark_plot(fig, 310), use_container_width=True)
        else:
            st.info("No trip data to analyze.")

    st.write("")
    st.markdown('<div class="panel-title">Distance by delivery trip</div>', unsafe_allow_html=True)
    if trips:
        dist_df = pd.DataFrame({
            "Trip": [f"Trip {i+1}" for i in range(len(trips))],
            "Distance (km)": [t["distance"] for t in trips],
            "Duration (min)": [t["duration"] for t in trips],
        })
        fig = px.line(
            dist_df, x="Trip", y="Distance (km)", markers=True,
            color_discrete_sequence=["#ff922e"],
        )
        st.plotly_chart(dark_plot(fig, 300), use_container_width=True)
        st.dataframe(dist_df.round(2), use_container_width=True, hide_index=True)
    else:
        st.info("No route data to analyze.")

# =========================================================
# PAGE: SETTINGS
# =========================================================

elif page == "Settings":
    page_header("System Settings", "Configure fleet assumptions and inspect project data")

    c1, c2, c3 = st.columns(3)
    c1.metric("Vehicle capacity", f"{capacity} items")
    c2.metric("Delivery speed", f"{speed} km/h")
    c3.metric("Campus locations", len(campus))

    st.write("")
    st.markdown('<div class="panel-title">📍 Campus location register</div>', unsafe_allow_html=True)
    st.dataframe(campus, use_container_width=True, hide_index=True)

    st.write("")
    st.markdown('<div class="panel-title">Data export</div>', unsafe_allow_html=True)
    d1, d2 = st.columns(2)
    with d1:
        st.download_button(
            "⬇ Download campus locations",
            data=campus.to_csv(index=False),
            file_name="campus_locations.csv",
            mime="text/csv",
            use_container_width=True,
        )
    with d2:
        st.download_button(
            "⬇ Download current orders",
            data=st.session_state.orders.to_csv(index=False),
            file_name="campus_orders.csv",
            mime="text/csv",
            use_container_width=True,
        )

# -------------------------- FOOTER -------------------------

st.markdown(
    """
    <div style="text-align:center; color:#737d87; padding:2rem 0 0.5rem 0;
                border-top:1px solid #30363d; margin-top:2rem; font-size:0.75rem;">
        CAMPUSFLOW &nbsp;•&nbsp; Campus Canteen Delivery Route Planning System
        <br>Built with Python, Streamlit, Pandas, Folium and Plotly
    </div>
    """,
    unsafe_allow_html=True,
)
