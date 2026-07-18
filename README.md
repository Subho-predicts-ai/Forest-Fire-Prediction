# 🔥 Forest Fire Intelligence Dashboard

A real-time Forest Fire Intelligence Dashboard that leverages NASA FIRMS satellite data to detect, analyze, and visualize active fire hotspots across India. The system processes raw satellite detections, computes risk scores, and presents them on an interactive geospatial dashboard for monitoring and analysis.

---

## 📌 Features

- 🌍 Live NASA FIRMS satellite fire detection data
- 📍 Interactive map with fire hotspot markers
- 🔥 Heatmap visualization of fire intensity
- 🚦 Risk classification (Low, Medium, High)
- 📊 Dashboard statistics and metrics
- 📋 Fire detection data table
- 🔄 Automated data fetching and preprocessing pipeline
- 🎯 Built using Python and Streamlit

---

## 🏗️ Project Architecture

```
NASA FIRMS API
        │
        ▼
fetch_firms.py
        │
        ▼
fires_raw.csv
        │
        ▼
process_data.py
        │
        ▼
fires_processed.csv
        │
        ▼
Streamlit Dashboard
```

---

## 📁 Project Structure

```
Forest Fire Prediction/
│
├── data/
│   ├── fires_raw.csv
│   └── fires_processed.csv
│
├── fetch_firms.py          # Downloads latest fire data from NASA FIRMS
├── process_data.py         # Computes fire risk scores
├── app.py                  # Streamlit dashboard
├── test.py                 # Testing utilities
├── requirements.txt
└── README.md
```

---

## 🚀 Technologies Used

| Category | Technologies |
|----------|--------------|
| Programming | Python |
| Dashboard | Streamlit |
| Data Processing | Pandas |
| Mapping | Folium, Streamlit-Folium |
| Satellite Data | NASA FIRMS API |
| HTTP Requests | Requests |

---

## ⚙️ Installation

Clone the repository

```bash
git clone <repository-url>
cd Forest-Fire-Prediction
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 NASA FIRMS API Setup

1. Create a free NASA Earthdata account.
2. Generate a FIRMS Map Key.
3. Open `fetch_firms.py`.
4. Replace:

```python
API_KEY = "YOUR_API_KEY"
```

with your personal API key.

---

## ▶️ Running the Project

### Step 1: Download latest satellite fire data

```bash
python fetch_firms.py
```

This downloads the latest NASA FIRMS fire detections and stores them in:

```
data/fires_raw.csv
```

---

### Step 2: Process the data

```bash
python process_data.py
```

This computes:

- Fire Risk Score
- Risk Level (Low / Medium / High)

and stores the processed data in:

```
data/fires_processed.csv
```

---

### Step 3: Launch the dashboard

```bash
streamlit run app.py
```

The dashboard will open automatically in your browser.

---

## 📊 Risk Scoring Logic

The system currently computes fire risk using:

- Satellite Brightness Temperature
- Fire Radiative Power (FRP)

Example:

| Brightness | FRP | Risk Score | Risk Level |
|------------|-----|------------|------------|
| 331 K | 4.6 | 30 | Low |
| 340 K | 8.8 | 60 | Medium |
| 342 K | 12 | 100 | High |

This scoring mechanism provides an interpretable estimate of fire severity and can be extended with machine learning in future versions.

---

## 🗺 Dashboard Features

- Interactive India map
- Fire hotspot visualization
- Heatmap overlay
- Fire statistics
- Risk-level filtering
- Fire detection table
- Marker popups with fire information

---

## 🔮 Future Improvements

- Weather API integration (Temperature, Humidity, Wind Speed)
- Machine Learning-based fire risk prediction
- Historical fire trend analysis
- State-wise fire statistics
- Time-series visualization
- Automatic periodic data refresh
- Forest boundary overlays
- Alert notification system
- Downloadable reports
- Cloud deployment

---

## 📚 Data Source

The project uses near real-time satellite fire detection data provided by:

**NASA FIRMS (Fire Information for Resource Management System)**

The dataset contains:

- Latitude
- Longitude
- Brightness Temperature
- Fire Radiative Power (FRP)
- Acquisition Date
- Acquisition Time
- Satellite Information
- Day/Night Indicator

---

## 🎯 Learning Outcomes

This project demonstrates:

- REST API integration
- Geospatial data visualization
- Data preprocessing pipelines
- Risk assessment
- Interactive dashboard development
- Satellite data analytics
- Python-based data engineering

---

## 📄 License

This project is intended for educational and research purposes.
Satellite fire detection data is provided by NASA FIRMS.
