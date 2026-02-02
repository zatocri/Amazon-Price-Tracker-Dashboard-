Amazon Price Monitor & Tracker

A full-stack web scraping solution designed to track, store, and visualize Amazon product prices over time. This project utilizes a Scrapy-based backend with ZenRows integration to bypass advanced anti-bot measures and a Streamlit frontend for data visualization.
Features

    Anti-Bot Bypass: Integrated with ZenRows API to handle JavaScript rendering, premium proxies, and anti-bot challenges.

    Persistent Storage: Uses an SQLite database to maintain product metadata and a complete history of price fluctuations.

    Interactive Dashboard: A Streamlit interface that allows users to add products and view price trends via Plotly charts.

    Manual Control: Users can trigger the Scrapy spider directly from the web interface via a subprocess runner.

    Data Cleaning: Custom pipeline logic to handle various currency formats and localized pricing strings.

    Containerized Deployment: Ready for production using Docker and Docker Compose for easy scaling and portability.

Tech Stack

    Language: Python 3.10

    Scraping Framework: Scrapy

    Anti-Scraping: ZenRows API

    Frontend/UI: Streamlit

    Data Visualization: Plotly

    Database: SQLite3

    Infrastructure: Docker, Railway 

Project Structure

    App.py: The Streamlit dashboard and user interface.

    database.py: Database initialization and helper functions for CRUD operations.

    run_scraper.py: A wrapper script to execute Scrapy commands from the Python environment.

    Dockerfile: Instructions for building a lightweight Python environment for the application.

    docker-compose.yml: Orchestration for the container, database volume persistence, and environment variables.

    ecomerceStart/: Core Scrapy project directory.

        spiders/amazon_spider.py: Spider logic for extracting product data.

        pipelines.py: Logic for cleaning scraped data and saving it to the database.

        middlewares.py: ZenRows API integration for request proxying.

Installation & Setup
Using Docker (Recommended)

This method ensures all system dependencies (like build tools for lxml) are handled automatically.

    Clone the repository:
    Bash

    git clone https://github.com/zatocri/Amazon-Price-Tracker-Dashboard-.git
    cd ecomerceStart

    Set up environment variables: Create a .env file in the root directory and add your API key:
    Code snippet

    ZENROWS_API_KEY=your_key_here

    Launch the container:
    Bash

    docker-compose up --build

    Access the app: Open http://localhost:8501 in your browser.

Manual Setup

    Install dependencies: pip install -r requirements.txt.

    Initialize Database: python database.py.

    Run: streamlit run App.py.

Usage

    Open the Streamlit app in your browser.

    Paste an Amazon product URL into the "Control Panel" and click Track Product.

    Click Run Scraper Now to trigger the spider and update current prices.

    View the interactive graph to see how the price has changed over time.