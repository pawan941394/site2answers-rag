import asyncio
from crawl4ai import AsyncWebCrawler

async def main():
    # Create an instance of AsyncWebCrawler
    async with AsyncWebCrawler() as crawler:
        # Run the crawler on a URL
        result = await crawler.arun(url="https://bharataiconnect.com/")

        # Print the extracted content
        print(result.markdown)

        # Persist extracted content to a text file
        output_path = "scrapping/scrape_output.txt"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(result.markdown)
        print(f"Saved markdown to {output_path}")

# Run the async main function
asyncio.run(main())