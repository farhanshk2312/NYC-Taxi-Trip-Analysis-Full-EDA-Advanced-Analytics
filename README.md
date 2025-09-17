# NYC Taxi Trip Analysis – Full EDA & Advanced Analytics

# Project Overview

This project performs a comprehensive Exploratory Data Analysis (EDA) and advanced analytics on the New York City Yellow Taxi dataset.
The analysis uncovers demand patterns, passenger behavior, trip dynamics, financial insights, payment trends, spatial hotspots, anomalies, and key revenue drivers from one of the largest urban mobility datasets in the world.


Data Source: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page (NYC Taxi & Limousine Commission (TLC) Yellow Taxi Trip Records 
    
    Format: Monthly Parquet files
    
    Magnitude:
    
        Each month contains 1–2 million trip records
        
        A full year can exceed 20 million rows
        
Dataset includes timestamps, passenger counts, fares, surcharges, tips, trip distances, payment methods, and geospatial pickup/dropoff zones


# Full Exploratory Data Analysis (EDA)

The pipeline runs a structured EDA on every monthly data append, ensuring results stay updated.


(1)  Dataset Overview

    Data schema and missing value analysis
    
    Distribution checks for key fields (fares, trips, durations, distances)

(2)  Temporal Analysis

    Hourly demand spikes (commute hours, nightlife)
    
    Day-of-week trends (weekday vs weekend travel)
    
    Daily and monthly ride volume patterns

(3)  Trip Distance & Duration

    Short (<2 miles), medium (2–10 miles), long (10+ miles) trips
    
    Manhattan core trips vs airport runs
    
    Speed analysis (distance ÷ duration)

(4)  Passenger Behavior

    Most rides with 1 passenger (~70%)
    
    Multi-passenger shared rides vs solo trips
    
    Revenue per passenger comparisons

(5)  Financial Insights

    Fare distributions (median $10–15, right tail for airports)
    
    Breakdown of surcharges (MTA, congestion, airport fees)
    
    Role of tips (average 15–20%) in revenue

(6)  Payment Behavior

    Credit card dominance vs cash payments
    
    Detection of disputes, no-charge, and voided trips

(7)  Spatial Analysis

    Pickup hotspots: Midtown, Downtown, JFK, LGA
    
    Dropoff hotspots: Home-bound locations with higher variance
    
    OD (Origin–Destination) matrix for commute vs leisure flows

(8)  Trend Analysis

    Longitudinal view of demand across days and months
    
    Seasonality and growth/decline patterns


# Advanced Analytics Exercises

The pipeline extends beyond basic EDA with targeted advanced analysis:


(1) Revenue Drivers

    Distance as the strongest predictor of fare amount
    
    Impact of tips and surcharges on total earnings


(2) Anomaly Detection

    Negative fares/tips (data errors)
    
    Zero-distance but positive-fare trips (flat-rate airport runs)
    
    Unrealistic durations (<1 min or >5 hrs)
    
    Passenger anomalies (0-passenger trips)


(3) Correlations & Key Drivers

    Heatmaps of numeric variables (fare, tips, distance, duration)
    
    Identifying top drivers of total fare amount


# Key Highlights

    Handles millions of rows per month efficiently with automated ingestion.
    
    Automatically appends new monthly data and refreshes the full analysis.
    
    Generates comprehensive insights across time, passengers, payments, and geography.
    
    Goes beyond descriptive analytics with anomaly detection & revenue driver analysis.


This project demonstrates the ability to manage large-scale real-world datasets, apply systematic EDA, and integrate advanced analytics for business-ready insights in the transportation & mobility sector.
