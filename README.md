# Real-Time Market Intelligence System for Indian Stock Market

This project is a technical assignment for the Software Developer Position at Qode Advisors LLP. It builds a data collection and analysis system to gather real-time market intelligence from Twitter/X.

## Overview

The system performs the following functions:

1. **Data Collection**: Scrapes tweets containing discussions about the Indian stock market using hashtags like `#nifty50`, `#sensex`, `#intraday`, and `#banknifty`.
2. **Data Processing**: Cleans, normalizes, and deduplicates the collected data.
3. **Data Storage**: Stores the processed data in an efficient Parquet format.
4. **Analysis & Insights**: Converts textual data into quantitative trading signals.

## Task Requirements

This project addresses all the key requirements of the assignment:

- **Data Collection**: Achieves a target of a minimum of 2000 tweets from the last 24 hours without using paid APIs.
- **Technical Implementation**: Includes production-ready code with robust error handling, logging, and documentation.
- **Data Processing & Storage**: Uses an efficient storage schema and handles Unicode characters.
- **Analysis & Insights**: Transforms text into numerical vectors and aggregates features into composite signals.
- **Performance Optimization**: Implements concurrent processing and memory-efficient data handling.

## Setup Instructions

### Prerequisites

- Python 3.8+
- `pip` package manager

### Environment Setup

1. **Clone the repository:**

    ```bash
    git clone <repository-url>
    cd <repository-name>
    ```

2. **Create and activate a virtual environment:**

    ```bash
    python -m venv venv
    ```

    - On macOS/Linux:

        ```bash
        source venv/bin/activate
        ```

    - On Windows:

        ```bash
        .\venv\Scripts\activate
        ```

3. **Install the required packages:**

    ```bash
    pip install -r requirements.txt
    ```

## How to Run the System

To run the entire data pipeline, execute the main script:

```bash
python src/main.py
