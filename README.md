<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner_dark.svg">
  <img alt="Nurlan Shabayev, Data and ML Engineer. Background: hourly demand series with a model forecast" src="banner_light.svg" width="100%">
</picture>

**Currently:** M.Sc. Statistics & Data Science at [KU Leuven](https://www.kuleuven.be/english/) (graduating June 2027), thesis on time-dependent ROC curves under dependent censoring<br>
**Previously:** B.Sc. Mathematics at [Nazarbayev University](https://nu.edu.kz/)<br>
**Based in:** Astana, Kazakhstan (UTC+5) · full overlap with European and Gulf working hours

I build ML pipelines end to end: pulling raw data from APIs, cleaning it, training and validating models, and shipping them in containers that non-technical people can use. My statistics background is there to make sure the results hold up in production.

```python
nurlan = {
    "role":      "Data & ML Engineer",
    "builds":    ["ML pipelines", "forecasting models", "deployed web apps"],
    "stack":     ["Python", "SQL", "PyTorch", "TensorFlow", "LightGBM", "Docker", "Git"],
    "stats":     ["time series", "survival analysis", "mixed models", "Bayesian inference"],
    "also":      ["R", "SAS (certified)", "MATLAB"],
    "speaks":    ["English", "Kazakh", "Russian"],
}
```

### Featured work

| Project | Problem | Result | Stack |
|---|---|---|---|
| [Bike traffic forecasting](https://github.com/Nurlan-Shabayev/flanders-bike-traffic) | 5 million hourly counts from 150 sensors in Flanders, joined with weather, holidays and location data | LightGBM, R² 0.93 one hour ahead. Served as a Shiny web app in Docker, with tests and CI | Python · LightGBM · Shiny · Docker |
| [LEGO minifigure classifier](https://github.com/Nurlan-Shabayev/lego-minifigure-classifier) | Tell which of 10 themes a minifigure comes from, using one photo. 11,300 catalogue images | Fine-tuned ConvNeXt-Tiny: 0.918 test accuracy, 0.891 macro F1. Grouped split to stop near-duplicate leakage. Exported to ONNX and runs in the browser · [live demo](https://huggingface.co/spaces/NurlanShabayev/lego-minifigure-classifier) | Python · PyTorch · ONNX |
| [Survival after critical illness](https://github.com/Nurlan-Shabayev/critical-illness-survival) | How much diagnosis drives survival for 9,105 seriously ill hospital patients | Showed that one hazard ratio per diagnosis hides the real pattern: coma has 8.8× the risk in the first month, but lower risk than chronic patients after 2 years. RMST, time-varying Cox and AFT models | R · survival · ggplot2 |

### Recently updated

<!-- recent:start -->
- [critical-illness-survival](https://github.com/Nurlan-Shabayev/critical-illness-survival): Survival analysis of 9,105 seriously ill hospital patients in R: Kaplan-Meier, RMST, Cox models with spline selection, proportional hazards checks, time-varying effects and AFT models. <sub>(Dec 2026 · R)</sub>
- [lego-minifigure-classifier](https://github.com/Nurlan-Shabayev/lego-minifigure-classifier): Classify LEGO minifigures into 10 themes from a photo. PyTorch transfer learning with ConvNeXt-Tiny (0.918 test accuracy), grouped split to avoid leakage, Gradio app in Docker. <sub>(Dec 2026 · Python)</sub>
- [flanders-bike-traffic](https://github.com/Nurlan-Shabayev/flanders-bike-traffic): End-to-end ML pipeline forecasting hourly bike traffic at 150 Flemish counting stations. LightGBM, Shiny app, Docker, CI. <sub>(Dec 2026 · Python)</sub>
<!-- recent:end -->

### Toolbox

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=postgresql&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![LightGBM](https://img.shields.io/badge/LightGBM-02569B?style=flat-square)
![XGBoost](https://img.shields.io/badge/XGBoost-189FDD?style=flat-square)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)
![R](https://img.shields.io/badge/R-276DC3?style=flat-square&logo=r&logoColor=white)
![SAS](https://img.shields.io/badge/SAS-0766D1?style=flat-square)

### Contact

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/nurlan-shabayev-81903626b)
[![Email](https://img.shields.io/badge/nurlan.shabay@gmail.com-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:nurlan.shabay@gmail.com)
