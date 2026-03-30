import requests
import csv


def api_connect():
  response = requests.get('https://data.cityofnewyork.us/resource/erm2-nwe9.json')

  response.raise_for_status()

  return response.json()





# def api_connect():

#   with open('../urban_logic_requests.csv', mode='r', encoding='utf-8') as data:
#     csv_reader = csv.DictReader(data)

#     data_list = [row for row in csv_reader]

#     return data_list

 