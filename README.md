# GhatWatch

GhatWatch shows how much water is expected in the Ganga at Rishikesh and Haridwar over the next 7 days.

**Try it here:** https://ghat-watch.streamlit.app

## Why I made this

I created GhatWatch out of my interest in river safety and the need to monitor changes in the Ganga's water discharge. Growing up in Haridwar, I wanted to explore how technology and data analysis could help track unusual changes in river flow. Through this project, I aim to build a simple experimental monitoring system that could contribute to better awareness and preparedness.

## How it works

1. It gets the river flow from the Open-Meteo Flood API.
2. It saves the readings in a SQLite database.
3. It compares each flow with the same month from 2002 to 2021.
4. It shows Normal, Watch or High.

## How to run it (Windows)

```
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

## Limits

- The flows are estimates, not real measurements.
- "High" means high for that month. It does not always mean a flood.
- This is a learning project, not an official warning.