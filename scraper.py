import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "https://bombayhighcourt.nic.in/causelist/display_causelist.php"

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

        records = []
        rows = table.find_all('tr')[1:] # Skip the header row
        for row in rows:
            cells = row.find_all('td')
            if len(cells) >= 5:
                pdf_link_tag = cells[0].find('a')
                records.append({
                    "Sr. No.": cells[0].text.strip(),
                    "Case": cells[1].text.strip(),
                    "Petitioner(s)": cells[2].text.strip(),
                    "Respondent(s)": cells[3].text.strip(),
                    "Advocate(s)": cells[4].text.strip(),
                    "PDF Link": pdf_link_tag['href'] if pdf_link_tag else "Not Available"
                })
        
        if not records:
             return None

        return pd.DataFrame(records)

    except requests.exceptions.RequestException as e:
        print(f"An error occurred while fetching data: {e}")
        return None

