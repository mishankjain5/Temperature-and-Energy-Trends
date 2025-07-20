# 📊 Analysis Report

This report presents insights into the relationship between **temperature variation** and **household electricity consumption** in Germany over the years.

---

## 🔍 1. How Does Temperature Variation Influence Electricity Consumption?

![Temp vs Energy](temp_energy_relationship.png)  
![Dual Axis Plot](monthly_energy_temp_dual_axis.png)

- This graph analyzes how monthly average temperature affects monthly energy consumption.
- The **regression line slopes downward**, indicating that as temperature increases, energy consumption tends to decrease.
- **One outlier** exists near 10°C with near-zero energy usage — likely due to missing or misrecorded data.
- **Pearson Correlation Coefficient**: -0.282 (p = 0.018)
  - A **weak negative correlation**, but statistically significant.

---

## 🍂 2. Seasonal Trends in Energy Consumption

![Seasonal Trends](seasonal_trends.png)

This graph compares average monthly energy consumption (in MWh) and average temperature (in °C) across seasons.

- A **clear inverse correlation** is visible between temperature and energy usage.
- **Winter** shows the highest energy consumption — mostly for heating.
- **Spring and Fall** show moderate temperatures and **lowest energy usage**, making them more efficient periods.
- **Summer** usage is moderate, suggesting **mild German summers**.

---

## 🔄 3. Correlation Summary & Future Work

- There is a **weak, negative correlation** between temperature and energy usage overall.
- The higher energy usage in **winter** supports the inference of **cold German winters**.
- These findings suggest **natural gas consumption data** could enhance the understanding of heating patterns.

> 🧪 **Future work**:  
> Incorporating a third dataset (e.g. natural gas consumption) may establish a stronger and more accurate relationship between temperature and household energy use in Germany.

---

_This analysis was conducted as part of the Temperature and Energy Trends in Germany project._
