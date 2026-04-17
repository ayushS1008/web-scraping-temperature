import requests
import selectorlib
from datetime import datetime
import time
import sqlite3

URL = "https://programmer100.pythonanywhere.com/"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) '
                  'AppleWebKit/537.36 (KHTML, like Gecko) '
                  'Chrome/39.0.2171.95 Safari/537.36'}
now = datetime.now()
timestamp_string = now.strftime('%y-%m-%d-%H-%M-%S')
connection = sqlite3.connect("data2.db")
row = []

def scrape(url):
    response = requests.get(url,headers=HEADERS)
    source = response.text
    return source

def extract(source):
    extractor = selectorlib.Extractor.from_yaml_file("extract2.yaml")
    value = extractor.extract(source)["temp"]
    return value

def store(extracted):
    row = []
    row.append(timestamp_string)
    row.append(extracted)
    cursor = connection.cursor()
    cursor.execute("INSERT INTO temp VALUES(?,?)", row)
    connection.commit()

def read(extracted):
    row = []
    row.append(timestamp_string)
    row.append(extracted)
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM temp WHERE date =? AND temperature=?", row)
    connection.commit()

while True:

    scraped = scrape(URL)
    extracted = extract(scraped)
    print(extracted)
    store(extracted)
    print(read(extracted))
    time.sleep(2)

