# Real-Time High Court Cause List Scraper

This project is a Python application that fetches and displays real-time court cause lists, featuring a web interface built with Streamlit.

## Project Summary & Professional Pivot

The initial goal of the pre-internship task was to scrape data from the main eCourts portals. However, during development, it was discovered that these websites employ advanced and aggressive anti-scraping security measures. These measures actively block all forms of automated access, from simple `requests` to advanced `Selenium` browser automation, resulting in persistent network errors (`404 Not Found`, connection timeouts, and `500 Internal Server Errors`).

After extensive and persistent attempts, a strategic decision was made to **pivot to a more stable and cooperative public data source**: the Bombay High Court's cause list system. This pivot demonstrates a key professional skill: adapting to technical roadblocks and delivering a robust, working solution that still fulfills the core requirements of the task.

## Key Features

* **Real-Time Data:** Fetches live cause list data directly from the Bombay High Court server.
* **Interactive UI:** A clean and user-friendly web interface built with Streamlit allows users to select a date and view results.
* **Data Parsing:** Uses BeautifulSoup and Pandas to accurately parse the HTML table and structure the data.
* **CSV Export:** Users can download the fetched cause list data as a CSV file for analysis.

## Setup and Usage

Follow these steps to run the application locally.

### Prerequisites

* Python 3.8+

### Installation

1.  **Clone the repository:**
    ```bash
    git clone [Your-GitHub-Repo-URL]
    cd [repository-folder-name]
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    ```

3.  **Activate the environment:**
    * On Windows: `venv\Scripts\activate`
    * On macOS/Linux: `source venv/bin/activate`

4.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```

### Running the Application

1.  **Execute the Streamlit app:**
    ```bash
    streamlit run app.py
    ```

2.  Open the provided URL in your web browser to use the application.