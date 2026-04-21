from __future__ import annotations

from datetime import date

import pandas as pd
import streamlit as st

from cheap_flights_december.amadeus import AmadeusClient
from cheap_flights_december.service import best_quote, quote_to_row, search_december_flights

st.set_page_config(page_title="December Flight Price Tracker", page_icon="✈️", layout="wide")

st.title("✈️ December Flight Price Tracker")
st.caption("Search cheapest flight dates between December 18, 2026 and December 24, 2027.")

with st.sidebar:
    st.header("Search options")
    client_id = st.text_input("Amadeus Client ID", type="password")
    client_secret = st.text_input("Amadeus Client Secret", type="password")
    origin = st.text_input("Origin (IATA)", value="JFK", max_chars=3)
    destination = st.text_input("Destination (IATA)", value="LHR", max_chars=3)
    start_date = st.date_input("Start date", value=date(2026, 12, 18))
    end_date = st.date_input("End date", value=date(2027, 12, 24))
    adults = st.number_input("Adults", min_value=1, max_value=9, value=1)
    max_results = st.slider("Max offers per date", min_value=1, max_value=20, value=10)
    non_stop = st.checkbox("Non-stop only", value=False)

    run_search = st.button("Find cheap flights", type="primary", use_container_width=True)

if run_search:
    if not client_id or not client_secret:
        st.error("Please provide Amadeus credentials in the sidebar.")
    elif end_date < start_date:
        st.error("End date must be after start date.")
    else:
        with st.spinner("Searching fares across December dates..."):
            try:
                client = AmadeusClient(client_id=client_id, client_secret=client_secret)
                quotes = search_december_flights(
                    client=client,
                    origin=origin,
                    destination=destination,
                    start=start_date,
                    end=end_date,
                    adults=int(adults),
                    max_results=max_results,
                    non_stop=non_stop,
                )
            except Exception as exc:
                st.exception(exc)
                quotes = []

        if not quotes:
            st.warning("No offers were returned for the selected settings.")
        else:
            best = best_quote(quotes)
            assert best is not None

            col1, col2, col3 = st.columns(3)
            col1.metric("Best price", f"{best.price_total:.2f} {best.currency}")
            col2.metric("Best departure", best.departure_date)
            col3.metric("Dates with offers", str(len(quotes)))

            rows = [quote_to_row(q) for q in quotes]
            df = pd.DataFrame(rows)
            st.subheader("All dates ranked by cheapest fare")
            st.dataframe(df, use_container_width=True, hide_index=True)

            with st.expander("Top 5 cheapest dates", expanded=True):
                st.table(df.head(5))
else:
    st.info("Configure your route and click **Find cheap flights** to start.")
