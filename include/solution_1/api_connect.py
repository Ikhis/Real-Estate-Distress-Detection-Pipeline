"""
API Data Extraction Script

This module provides a function to fetch NYC 311 complaint data
from the official NYC Open Data API.

Key operations performed:
- Sends an HTTP GET request to the NYC Open Data endpoint
- Validates the response status
- Parses and returns the response in JSON format

Output:
- A list of JSON records representing 311 service requests

Note:
- Raises an exception if the API request fails
- Intended for use in data ingestion pipelines (e.g., Airflow tasks)
"""

import requests
import csv


def api_connect():
  """
  Fetch data from the NYC Open Data API.

  This function makes a GET request to the NYC 311 complaints endpoint,
  validates the response, and returns the data in JSON format.

  Returns:
      list: A list of dictionaries containing complaint records.

  Raises:
      requests.exceptions.HTTPError: If the API request fails.
  """
  response = requests.get('https://data.cityofnewyork.us/resource/erm2-nwe9.json')

  response.raise_for_status()

  return response.json()