# Flight Price Alert System

A Python project that retrieves flight information using the SerpApi Google Flights API, with the goal of monitoring flight prices and notifying users when prices meet specified conditions.

## Technologies Used

- Python
- Requests
- Requests-Cache
- SerpApi
- Python-dotenv
- CallMeBot
- smtplib

## Current Progress

- [x] SerpApi integration
- [x] Retrieving flight search results
- [x] Working with JSON API responses
- [x] Environment variable configuration
- [x] Implementing selective response caching
- [x] Flight price comparison
- [x] Automated price monitoring
- [x] SMS notifications
- [x] Email notifications

## Setup

1. Clone this repository.
2. Create a virtual environment:

   `python -m venv venv`

3. Activate the environment:

   `source venv/Scripts/activate`

4. Install dependencies:

   `pip install -r requirements.txt`

5. Create a `.env` file and add your API credentials using `.env.example` as a reference.

6. Run the application:

   `python main.py`

## Project Status

Work in progress. Features and functionality are being developed incrementally.