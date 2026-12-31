
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Smart Traffic Management",
    page_icon="🚦",
    layout="wide"
)


# --------------------------------------------------
# EXTRA LARGE FONT SIZE AND DASHBOARD STYLING
# --------------------------------------------------

st.markdown("""
<style>

/* Main dashboard text */
html, body, [class*="stApp"] {
    font-size: 24px !important;
}

/* Main heading */
h1 {
    font-size: 48px !important;
    font-weight: 800 !important;
}

/* Section headings */
h2 {
    font-size: 38px !important;
    font-weight: 700 !important;
}

h3 {
    font-size: 32px !important;
    font-weight: 700 !important;
}

/* Paragraphs and general text */
p, li, label, .stMarkdown {
    font-size: 24px !important;
}

/* Sidebar */
[data-testid="stSidebar"] * {
    font-size: 23px !important;
}

/* Dropdown text */
[data-baseweb="select"] * {
    font-size: 22px !important;
}

/* Dashboard metrics */
[data-testid="stMetricValue"] {
    font-size: 38px !important;
    font-weight: bold !important;
}

[data-testid="stMetricLabel"] {
    font-size: 23px !important;
}

/* Tables */
[data-testid="stDataFrame"] * {
    font-size: 21px !important;
}

/* Alerts */
[data-testid="stAlert"] * {
    font-size: 23px !important;
}

/* Captions */
[data-testid="stCaptionContainer"] * {
    font-size: 19px !important;
}

/* Buttons */
.stButton button {
    font-size: 23px !important;
}

/* Expanders */
[data-testid="stExpander"] * {
    font-size: 22px !important;
}

</style>
""", unsafe_allow_html=True)



# --------------------------------------------------
# DASHBOARD TITLE
# --------------------------------------------------

st.title("🚦 Smart Traffic Congestion Management System")

st.write(
    "Monitoring and analysing traffic congestion "
    "during school and office peak hours."
)

st.caption(
    "Prototype locations: Chennai, Tamil Nadu | "
    "Bengaluru, Karnataka"
)


# --------------------------------------------------
# SIDEBAR SETTINGS
# --------------------------------------------------

st.sidebar.header("Traffic Settings")

# City selection

city = st.sidebar.selectbox(
    "Select City",
    [
        "Chennai",
        "Bengaluru"
    ]
)


# Location selection

locations = {
    "Chennai": [
        "Anna Salai",
        "T. Nagar",
        "Guindy",
        "OMR (Old Mahabalipuram Road)",
        "Tambaram"
    ],

    "Bengaluru": [
        "Majestic",
        "Silk Board Junction",
        "Electronic City",
        "Marathahalli",
        "Whitefield"
    ]
}

location = st.sidebar.selectbox(
    "Select Traffic Location",
    locations[city]
)


# Time period selection

period = st.sidebar.selectbox(
    "Select Traffic Period",
    [
        "School Morning (7:30 AM - 9 AM)",
        "Office Morning (8 AM - 10 AM)",
        "School Afternoon (1 PM - 3 PM)",
        "Office Evening (5 PM - 8 PM)",
        "Normal Hours"
    ]
)


# --------------------------------------------------
# TRAFFIC DATA
# SIMULATED VALUES FOR PROJECT DEMONSTRATION
# --------------------------------------------------

traffic_data = {

    "Chennai": {

        "Anna Salai": {
            "School Morning (7:30 AM - 9 AM)": 65,
            "Office Morning (8 AM - 10 AM)": 105,
            "School Afternoon (1 PM - 3 PM)": 55,
            "Office Evening (5 PM - 8 PM)": 115,
            "Normal Hours": 35
        },

        "T. Nagar": {
            "School Morning (7:30 AM - 9 AM)": 85,
            "Office Morning (8 AM - 10 AM)": 90,
            "School Afternoon (1 PM - 3 PM)": 100,
            "Office Evening (5 PM - 8 PM)": 110,
            "Normal Hours": 40
        },

        "Guindy": {
            "School Morning (7:30 AM - 9 AM)": 75,
            "Office Morning (8 AM - 10 AM)": 115,
            "School Afternoon (1 PM - 3 PM)": 60,
            "Office Evening (5 PM - 8 PM)": 120,
            "Normal Hours": 35
        },

        "OMR (Old Mahabalipuram Road)": {
            "School Morning (7:30 AM - 9 AM)": 55,
            "Office Morning (8 AM - 10 AM)": 120,
            "School Afternoon (1 PM - 3 PM)": 50,
            "Office Evening (5 PM - 8 PM)": 125,
            "Normal Hours": 40
        },

        "Tambaram": {
            "School Morning (7:30 AM - 9 AM)": 100,
            "Office Morning (8 AM - 10 AM)": 90,
            "School Afternoon (1 PM - 3 PM)": 105,
            "Office Evening (5 PM - 8 PM)": 100,
            "Normal Hours": 35
        }
    },


    "Bengaluru": {

        "Majestic": {
            "School Morning (7:30 AM - 9 AM)": 90,
            "Office Morning (8 AM - 10 AM)": 105,
            "School Afternoon (1 PM - 3 PM)": 80,
            "Office Evening (5 PM - 8 PM)": 115,
            "Normal Hours": 40
        },

        "Silk Board Junction": {
            "School Morning (7:30 AM - 9 AM)": 95,
            "Office Morning (8 AM - 10 AM)": 125,
            "School Afternoon (1 PM - 3 PM)": 75,
            "Office Evening (5 PM - 8 PM)": 130,
            "Normal Hours": 45
        },

        "Electronic City": {
            "School Morning (7:30 AM - 9 AM)": 75,
            "Office Morning (8 AM - 10 AM)": 120,
            "School Afternoon (1 PM - 3 PM)": 65,
            "Office Evening (5 PM - 8 PM)": 125,
            "Normal Hours": 35
        },

        "Marathahalli": {
            "School Morning (7:30 AM - 9 AM)": 85,
            "Office Morning (8 AM - 10 AM)": 125,
            "School Afternoon (1 PM - 3 PM)": 70,
            "Office Evening (5 PM - 8 PM)": 130,
            "Normal Hours": 40
        },

        "Whitefield": {
            "School Morning (7:30 AM - 9 AM)": 70,
            "Office Morning (8 AM - 10 AM)": 115,
            "School Afternoon (1 PM - 3 PM)": 65,
            "Office Evening (5 PM - 8 PM)": 120,
            "Normal Hours": 35
        }
    }
}


# --------------------------------------------------
# TRAFFIC CLASSIFICATION
# --------------------------------------------------

def classify_traffic(vehicles):

    if vehicles < 30:
        return "Low"

    elif vehicles <= 60:
        return "Moderate"

    else:
        return "High"


# --------------------------------------------------
# GET SELECTED TRAFFIC VALUES
# --------------------------------------------------

# Get all traffic data for selected city

city_data = traffic_data[city]

# Get selected location data

selected_data = city_data[location]

# Get vehicle count for selected time period

vehicles = selected_data[period]


# --------------------------------------------------
# CREATE DATAFRAME FOR ALL LOCATIONS
# --------------------------------------------------

df = pd.DataFrame(
    [
        {
            "Road": road,
            "Vehicles": values[period]
        }
        for road, values in city_data.items()
    ]
)

# Classify congestion for all locations

df["Traffic Status"] = df["Vehicles"].apply(
    classify_traffic
)


# --------------------------------------------------
# DASHBOARD METRICS
# --------------------------------------------------

st.subheader("Traffic Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Vehicles",
    int(df["Vehicles"].sum())
)

col2.metric(
    "Most Congested Location",
    df.loc[df["Vehicles"].idxmax(), "Road"]
)

col3.metric(
    "High Traffic Locations",
    int((df["Traffic Status"] == "High").sum())
)


# --------------------------------------------------
# DISPLAY LOCATION INFORMATION
# --------------------------------------------------

st.subheader("Selected Traffic Information")

st.write("**City:**", city)

st.write("**Location:**", location)

st.write("**Time Period:**", period)

st.write(
    "**Traffic Count:**",
    vehicles,
    "simulated vehicles"
)

st.write(
    "**Traffic Status:**",
    classify_traffic(vehicles)
)


# --------------------------------------------------
# ROAD-WISE TRAFFIC CONDITIONS
# --------------------------------------------------

st.subheader("Road-wise Traffic Conditions")

st.dataframe(
    df,
    use_container_width=True
)


# --------------------------------------------------
# TRAFFIC DENSITY ANALYSIS
# --------------------------------------------------

st.subheader("Traffic Density Analysis")

# Compare selected location across all time periods

comparison_df = pd.DataFrame(
    list(selected_data.items()),
    columns=["Time Period", "Vehicles"]
)

comparison_df["Traffic Status"] = (
    comparison_df["Vehicles"].apply(classify_traffic)
)

fig = px.bar(
    comparison_df,
    x="Time Period",
    y="Vehicles",
    color="Traffic Status",
    title=f"Traffic Analysis - {location}, {city}",
    color_discrete_map={
        "Low": "green",
        "Moderate": "orange",
        "High": "red"
    }
)

fig.update_layout(
    font=dict(size=17),
    title_font_size=25,
    xaxis_title_font_size=19,
    yaxis_title_font_size=19,
    xaxis_tickangle=-25
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# --------------------------------------------------
# CONGESTION ALERTS
# --------------------------------------------------

st.subheader("Traffic Alerts")

for _, row in df.iterrows():

    if row["Traffic Status"] == "High":

        st.error(
            f"Heavy traffic detected at {row['Road']}, {city}!"
        )

    elif row["Traffic Status"] == "Moderate":

        st.warning(
            f"Moderate traffic at {row['Road']}, {city}."
        )

    else:

        st.success(
            f"Traffic is normal at {row['Road']}, {city}."
        )


# --------------------------------------------------
# SMART TRAFFIC SIGNAL ALLOCATION
# --------------------------------------------------

st.subheader("Suggested Traffic Signal Timing")

green_budget = 90

total_vehicles = df["Vehicles"].sum()

df["Green Signal (seconds)"] = (
    df["Vehicles"] / total_vehicles * green_budget
).round().astype(int)

st.dataframe(
    df[
        [
            "Road",
            "Vehicles",
            "Green Signal (seconds)"
        ]
    ],
    use_container_width=True
)


# --------------------------------------------------
# FINAL INFORMATION
# --------------------------------------------------

st.info(
    "Traffic values are simulated for academic "
    "demonstration purposes. Signal timings are "
    "software recommendations and are not connected "
    "to actual road traffic signals."
)

st.caption(
    "Smart Traffic Congestion Management System | "
    "Python Software Prototype"
)
