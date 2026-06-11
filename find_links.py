import asyncio
from crawl4ai import AsyncWebCrawler

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url="https://www.mkdigitalmare.com/"
        )

        print("\n=== INTERNAL LINKS ===\n")

        if "internal" in result.links:
            for link in result.links["internal"]:
                print(link.get("href"))
        else:
            print("No internal links found")

if __name__ == "__main__":
    asyncio.run(main())