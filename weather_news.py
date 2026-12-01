
from ddgs import DDGS


def search_weather_news(city: str) -> str:
    """
    Search for the latest weather news for the given city
    using the free DuckDuckGo News search service.
    No API key is required.
    """

    print(f"\nSearching weather news for {city}...\n")

    results = DDGS().news(
        query=f"{city} weather today",
        max_results=5
    )

    news_list = list(results)

    if not news_list:
        return (
            "No weather news found.\n"
            "Try another city.\n"
            "Please try again later."
        )

    # Display only three short news headlines
    output_lines = []

    for index, news in enumerate(news_list[:3], start=1):
        headline = news.get("title", "Weather update unavailable")

        # Keep each headline short
        if len(headline) > 110:
            headline = headline[:107] + "..."

        output_lines.append(f"{index}. {headline}")

    return "\n".join(output_lines)


def main():
    city = input("Which city? ").strip()

    if not city:
        print("Please enter a valid city.")
        return

    try:
        weather_news = search_weather_news(city)

        print("\n---------- Weather News ----------")
        print(weather_news)

    except Exception as error:
        print(f"Search error: {error}")


if __name__ == "__main__":
    main()
