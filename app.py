import streamlit as st
from datetime import date
import scraper

# --- Page Configuration ---
st.set_page_config(
    page_title="High Court Cause List Scraper",
    page_icon="⚖️",
    layout="wide" # Use wide layout to better display the table
)

# --- Main UI ---
st.title("High Court Real-Time Cause List Scraper ⚖️")
st.info("This application fetches live cause list data from the Bombay High Court (Aurangabad Bench).")

# --- UI Elements ---
# I've set a default date from the past so you can test and see a real cause list immediately
default_test_date = date(2024, 10, 16)
selected_date = st.date_input("1. Select Cause List Date:", default_test_date)

if st.button("🚀 Fetch Real-Time Cause List"):
    # Format the date into the DD-MM-YYYY string that the website expects
    date_str = selected_date.strftime("%d-%m-%Y")

    st.info(f"Requesting real-time data for {date_str}...")

    with st.spinner("Contacting the High Court server..."):
        # The scraper function now returns a DataFrame
        cause_list_df = scraper.get_cause_list(date_str)

    # --- Display Results ---
    if cause_list_df is not None and not cause_list_df.empty:
        st.success(f"✅ Success! Found {len(cause_list_df)} cases listed for {date_str}.")
        
        # Display the data in an interactive table
        st.dataframe(cause_list_df)

        # Create a downloadable CSV of the results
        csv = cause_list_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="Download data as CSV",
            data=csv,
            file_name=f'cause_list_{date_str}.csv',
            mime='text/csv',
        )
    else:
        st.warning("Request successful, but no cause list data was found for the selected date.")

# --- Footer ---
st.markdown("---")
st.markdown("Built by a future Python Developer Intern.")