---
marp: true
theme: dare-theme
paginate: True
---

<!-- Global style -->
<style>
  section {
    font-size: 32px;
  }
  h3, h4 {
    text-align: center;
  }
  h4 {
    color: #1f4e6d;
  }
  img {
    margin: 0 auto;
  }
</style>

<!-- header: <span class="header-col header-text">DARE Deluxe Data Challenge (May. 2023)</span> <span class="header-col header-logo"><img src="assets/dare-logo-2.webp"></span> -->

# Data Description

For this challenge we will be working with Soil Moisture data from Willem's ongoing project.

<figure>
<img src="assets/soil-moisture-gauges.jpeg" alt="Aerial imaging of a rural area, with variable density vegetation, visible roads and two clusters of overlaid blue markers." width="1768px">
</figure>

---

# Soil Moisture

<img src="assets/rain-mulgate-WE-16-03-B3-lag-0.png" alt="Plot of rainfall, in millimetres, and soil moisture percentage, for the Mulgate site, from late 2021 to mid 2023." width="600px">

---

# Naming Convention

Feature short names (daily average or cumulative daily for rainfall):

- evap\_: Evaporation at various stations
- rain\_: Rainfall at various stations
- temp\_: Temperature at various stations (including max/min daily)
- relhumidity\_: Relative humidity at various stations
- solarrad\_: Solar radiation at various stations
- mlsp\_: Mean sea level pressure at various stations
- uv\_: UV index at various stations
- windspeed\_: Wind speed at various stations
- winddir\_: Wind direction at various stations
- v2_WE 16-03 B3: The name of the soil moisture gauge to predict
- \_lag1: Variable lagged by 1 day (lag2 = 2 days etc.)

We will try to predict gauge `v2_WE 16-03 B3`.

---

# Notes

You will be assessed on Brier Skill Score which is:

$$
BSS = 1 - \frac{MSE(y_{true}, y_{pred})}{MSE(y_{true}, y_{baseline})}
$$

Where our baseline is the previous day's soil moisture ($SM_{t-1}$).

Extra points also given for flair - e.g., if you can get a model working without the use of the $SM_{t-1}$ in validation/testing (i.e., able to predict beyond the next day).

Travis and Josh will judge the winner.

Test is password protected - the password will be given at the end.
