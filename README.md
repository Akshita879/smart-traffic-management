# 🚦 Smart Traffic Congestion Management System

A Python-based **Smart Traffic Congestion Management System** developed using Streamlit to monitor, analyse, and visualize traffic congestion across selected locations in Chennai and Bengaluru.

The application simulates vehicle counts during different school and office peak hours, identifies congested roads, generates traffic alerts, and suggests traffic signal timings based on vehicle density.

## 🌐 Live Demo

**[Click here to view the deployed application](https://traffic-management-050303.streamlit.app/)**

## 📌 Project Overview

Traffic congestion is a common problem in major cities, particularly during school and office peak hours. Increased vehicle density can lead to longer travel times, delays, and inefficient utilization of road infrastructure.

This project presents a software-based prototype that demonstrates how traffic data can be analysed to identify congested locations and suggest appropriate traffic signal timings.

The application provides an interactive dashboard where users can select a city, traffic location, and time period to view simulated traffic conditions.

## 🎯 Objectives

- To monitor simulated traffic density across selected city locations.
- To identify roads experiencing high traffic congestion.
- To analyse traffic variations during school and office peak hours.
- To classify traffic conditions into Low, Moderate, and High categories.
- To generate alerts based on traffic congestion levels.
- To suggest green signal timings according to vehicle density.
- To provide an interactive dashboard for traffic analysis and visualization.

## 🏙️ Cities and Locations Covered

The prototype covers two major Indian cities.

### Chennai, Tamil Nadu

1. Anna Salai
2. T. Nagar
3. Guindy
4. OMR (Old Mahabalipuram Road)
5. Tambaram

### Bengaluru, Karnataka

1. Majestic
2. Silk Board Junction
3. Electronic City
4. Marathahalli
5. Whitefield

## ⏰ Traffic Monitoring Periods

The application provides five selectable traffic periods:

- School Morning (7:30 AM – 9 AM)
- Office Morning (8 AM – 10 AM)
- School Afternoon (1 PM – 3 PM)
- Office Evening (5 PM – 8 PM)
- Normal Hours

Users can compare traffic conditions across these periods for the selected location.

## ⚙️ Key Features

### 1. Interactive Traffic Dashboard
- City selection between Chennai and Bengaluru.
- Selection of individual traffic locations.
- Selection of different traffic monitoring periods.
- Dynamic dashboard updates based on user selections.

### 2. Traffic Overview
Displays important traffic metrics:

- Total Vehicles: Combined simulated vehicle count across the selected city's five locations.
- Most Congested Location: Road with the highest vehicle count.
- High Traffic Locations: Number of locations classified as having high traffic.

### 3. Traffic Classification

Traffic conditions are classified based on the simulated vehicle count.

| Vehicle Count | Traffic Status |
|---|---|
| Below 30 | Low |
| 30–60 | Moderate |
| Above 60 | High |

### 4. Road-wise Traffic Analysis

Displays a table containing:
- Road name
- Vehicle count
- Traffic status

This helps compare congestion levels across different locations.

### 5. Traffic Density Visualization

Uses an interactive Plotly bar chart to display vehicle counts across all five monitoring periods for the selected location.

Traffic levels are represented using different colors:
- 🟢 Green – Low Traffic
- 🟠 Orange – Moderate Traffic
- 🔴 Red – High Traffic

### 6. Traffic Congestion Alerts

The system generates alerts based on traffic classification:

- High traffic: Heavy traffic detected.
- Moderate traffic: Moderate traffic conditions.
- Low traffic: Traffic conditions are normal.

### 7. Smart Traffic Signal Allocation

The application suggests green signal durations based on the proportion of vehicles at each location.

A total green signal allocation budget of 90 seconds is considered.

**Formula:**

Green Signal Time = (Vehicles at a Location / Total Vehicles) × 90

This provides an illustrative way of distributing green signal time according to traffic density.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application and dashboard |
| Pandas | Data handling and analysis |
| Plotly Express | Interactive traffic visualization |
| Git | Version control |
| GitHub | Source code hosting |
| Streamlit Community Cloud | Application deployment |

## 📂 Project Structure

```text
smart-traffic-management/
│
├── app.py
│
├── requirements.txt
│
└── README.md
```

### File Description

- `app.py` – Contains the complete Python application, simulated traffic dataset, traffic classification, dashboard, alerts, graphs, and signal allocation logic.
- `requirements.txt` – Contains the Python libraries required to run the application.
- `README.md` – Contains project documentation and setup instructions.

## 🚀 Installation and Execution

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Akshita879/smart-traffic-management.git
```

### Step 2: Navigate to the Project Directory

```bash
cd smart-traffic-management
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

### Step 5: Open the Application

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open the URL in your web browser to access the dashboard.

## 📦 Requirements

The project requires the following Python libraries:

```text
streamlit
pandas
plotly
```

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud** and connected to the GitHub repository.

Live Application:

**https://traffic-management-050303.streamlit.app/**

The application can be accessed through a web browser without requiring a local Python installation.

## ⚠️ Important Note

This project is a software-based academic prototype.

- Vehicle counts are simulated demonstration values and are not collected from actual traffic sensors.
- Traffic conditions are based on predefined sample data.
- Signal timings are illustrative software recommendations.
- The application is not connected to real-world traffic lights or traffic control infrastructure.

## 🔮 Future Enhancements

The system can be extended with the following features:

- Integration with real-time traffic data APIs.
- IoT-based vehicle detection using IR sensors or other traffic sensors.
- Automatic vehicle counting using computer vision.
- Machine learning-based traffic congestion prediction.
- Dynamic traffic signal optimization.
- Emergency vehicle priority management.
- Map-based traffic visualization.

## 🎓 Project Purpose

This project demonstrates the application of Python programming, data analysis, visualization, and interactive dashboard development to a real-world traffic management problem.

It serves as an academic prototype illustrating how data-driven approaches can support smarter traffic monitoring and signal allocation.

---

**Project:** Smart Traffic Congestion Management System  
**Developed using:** Python, Streamlit, Pandas and Plotly  
**Deployment:** Streamlit Community Cloud

🚦 *Towards smarter and more efficient traffic management.*
