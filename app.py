
import requests
import streamlit as st

from analyzer import get_risk_level
from api_client import get_past_flows
from database import create_table, save_reading
from main import TOWNS, get_river_flow


@st.cache_data
def load_past_flows(latitude, longitude, month):
    return get_past_flows(latitude, longitude, month)


st.title("GhatWatch")
st.write("Estimated Ganga flow for the next 7 days")

town = st.selectbox("Choose a town", list(TOWNS))
latitude, longitude = TOWNS[town]

try:
    create_table()
    rows = []
    for date, flow in get_river_flow(latitude, longitude):
        if flow is None:
            continue
        save_reading(town, date, flow)
        past_flows = load_past_flows(latitude, longitude, date[5:7])
        level = get_risk_level(flow, past_flows)
        rows.append({"Date": date, "Flow": flow, "Level": level})

    st.line_chart(rows, x="Date", y="Flow")
    st.dataframe(rows)
except requests.RequestException:
    st.error("Could not get river data. Check your internet.")
except ValueError as error:
    st.error(f"Could not check the river level: {error}")

st.caption("A learning project using estimated data. Not an official flood warning.")