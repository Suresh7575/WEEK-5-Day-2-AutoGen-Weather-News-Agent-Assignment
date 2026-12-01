# AutoGen Weather News Agent Assignment

## Project Overview

This project is a simple Python weather-news search application. It asks the user for a city, searches DuckDuckGo News for weather-related updates, and displays up to three short headlines.

The project uses the free `ddgs` Python package. DuckDuckGo search does not require an API key.

> **Implementation note:** This version uses DuckDuckGo and regular Python only. It does not use an AutoGen `AssistantAgent` or an LLM to summarize results. Those components would require a separate model provider. The program displays shortened news headlines directly from the search results.

## Features

- Accepts a city name through `input()`.
- Searches DuckDuckGo News using the query `{city} weather today`.
- Retrieves up to five search results and displays up to three headlines.
- Shortens long headlines for easier reading.
- Handles empty city input, no search results, and search errors.
- Uses no API key and no `.env` file.

## Technology Stack

- Python 3.12
- DuckDuckGo Search (`ddgs`)
- Windows Command Prompt (CMD)

## Project Structure

```text
WEEK 5 · Day 2 AutoGen Weather News Agent Assignment/
│
├── venv312/
└── weather_news.py
```

The `venv312` folder contains the project's isolated Python environment. It should not normally be committed to GitHub.

## Setup and Installation

### 1. Open the project folder

Open Windows CMD and navigate to the project directory:

```cmd
cd /d "F:\Personal\GenAI Program\WEEK 5 · Day 2 AutoGen Weather News Agent Assignment"
```

### 2. Activate the virtual environment

```cmd
venv312\Scripts\activate
```

### 3. Install DuckDuckGo Search

```cmd
python -m pip install -U ddgs
```

### 4. Run the application

```cmd
python weather_news.py
```

## How It Works

1. The program asks the user to enter a city.
2. The `search_weather_news(city: str) -> str` function receives the city name.
3. The function uses `DDGS().news()` to search DuckDuckGo News for weather-related stories.
4. It retrieves up to five results.
5. It selects up to three headlines, shortens headlines longer than 110 characters, and prints them.

## Example Run

```text
Which city? Chennai

Searching weather news for Chennai...

---------- Weather News ----------
1. Example weather headline for Chennai
2. Example forecast update for Chennai
3. Example regional weather report
```

The headlines above are illustrative. Actual results depend on DuckDuckGo's available news results at runtime.

## Important Notes

- DuckDuckGo search is keyless, but results depend on the search service and internet connectivity.
- The application displays news headlines; it does not provide verified live weather measurements or forecasts.
- The number of displayed lines is up to three headlines. If fewer than three results are returned, fewer headlines will appear.
- This implementation is a DuckDuckGo-only Python version, not the full AutoGen LLM-agent workflow described in the original assignment.

## Learning Outcomes

- Creating and activating a Python virtual environment.
- Installing and verifying a third-party Python package.
- Importing and using the `DDGS` library.
- Writing a Python function with type hints and a descriptive docstring.
- Accepting user input and handling search results.
- Adding basic exception handling and formatting terminal output.

## Future Improvements

- Add an AutoGen `AssistantAgent` with a supported model provider.
- Summarize search results into exactly three concise lines.
- Include article sources and links.
- Add support for multiple cities in one run.