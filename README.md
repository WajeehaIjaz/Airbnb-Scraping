This project is a web scraping script built with Python that collects Airbnb listing data for Delhi, India. The script uses requests to fetch webpage content and BeautifulSoup to parse HTML elements. It automatically navigates through multiple pages and extracts important listing information such as property name, price, description, and reviews. The collected data is cleaned and stored in a Pandas DataFrame, then exported to a CSV file (Airbnd-Delhi.csv) for further analysis.

## Technologies Used

Python

Requests

BeautifulSoup

Pandas

## Features

Scrapes Airbnb listing data from multiple pages

Extracts key listing details (Name, Price, Description, Reviews)

Handles pagination automatically

Stores the scraped data in CSV format for analysis
