import asyncio
from crawl4ai import AsyncWebCrawler


async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url="https://www.mkdigitalmare.com/"
        )

        with open("homepage.txt", "w", encoding="utf-8") as file:
            file.write(result.markdown)

        print("Content saved successfully to homepage.txt")


if __name__ == "__main__":
    asyncio.run(main())