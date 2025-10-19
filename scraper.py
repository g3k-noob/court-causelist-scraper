import requests
from bs4 import BeautifulSoup
import pandas as pd

# --- THE FIX IS HERE ---
# This is the new, correct URL for the cause list page.
BASE_URL = "https://bombayhighcourt.nic.in/causelist/display_causelist.php"
# The old URL was "causelist_action.php"

def get_cause_list(date_str):
    """
    Fetches the real-time cause list for a given date from the Bombay High Court.
    """
    print(f"--- FETCHING REAL-TIME DATA ---")
    print(f"Requesting cause list for date: {date_str}")

    params = {
        'bhc_court': 'A', # 'A' is the code for Aurangabad Bench
        'bhc_date': date_str
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=20)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')
        table = soup.find('table', {'border': '1', 'cellspacing': '1', 'cellpadding': '1'})
        
        if not table:
            print("Request successful, but no cause list table was found for this date.")
            return None

        # --- Data Extraction Logic (This part was already correct) ---
        records = []
        rows = table.find_all('tr')[1:] 

        for row in rows:
            cells = row.find_all('td')
            if len(cells) >= 5:
                sr_no = cells[0].text.strip()
                case_details = cells[1].text.strip()
                petitioner = cells[2].text.strip()
                respondent = cells[3].text.strip()
                advocate = cells[4].text.strip()
                
                pdf_link_tag = cells[0].find('a')
                pdf_url = pdf_link_tag['href'] if pdf_link_tag else "Not Available"

                records.append({
                    "Sr. No.": sr_no,
                    "Case": case_details,
                    "Petitioner(s)": petitioner,
                    "Respondent(s)": respondent,
                    "Advocate(s)": advocate,
                    "PDF Link": pdf_url
                })
        
        if not records:
             print("Table found, but no records could be parsed.")
             return None

        df = pd.DataFrame(records)
        return df

    except requests.exceptions.RequestException as e:
        print(f"An error occurred while fetching data: {e}")
        return None

