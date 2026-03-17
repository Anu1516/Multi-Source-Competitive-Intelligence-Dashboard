"""Main script for Competitive Intelligence"""
import sys, os
sys.path.append(os.path.dirname(__file__))
from src.web_scraper import WebScraper
from src.sentiment_analyzer import SentimentAnalyzer

def main():
    print("=" * 80)
    print("MULTI-SOURCE COMPETITIVE INTELLIGENCE DASHBOARD")
    print("=" * 80)

    print("\n[1/2] Scraping competitor data...")
    scraper = WebScraper()
    data = scraper.scrape_competitor_website("https://example.com")
    print(f"Data collected: {data}")

    print("\n[2/2] Analyzing sentiment...")
    analyzer = SentimentAnalyzer()
    sentiment = analyzer.analyze_sentiment("This product is excellent and works great!")
    print(f"Sentiment: {sentiment}")

    print("\n" + "=" * 80)

if __name__ == "__main__":
    main()
