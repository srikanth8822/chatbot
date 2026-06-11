import asyncio
from crawl4ai import AsyncWebCrawler

urls = [
    "https://www.mkdigitalmare.com/",
    "https://www.mkdigitalmare.com/aboutus.php",
    "https://www.mkdigitalmare.com/webdesign.php",
    "https://www.mkdigitalmare.com/digitalmarketing.php",
]

async def main():
    all_content = ""

    async with AsyncWebCrawler() as crawler:
        for url in urls:
            print(f"Crawling: {url}")

            try:
                result = await crawler.arun(url=url)

                all_content += "\n\n"
                all_content += "=" * 80
                all_content += f"\nURL: {url}\n"
                all_content += "=" * 80
                all_content += "\n"
                all_content += result.markdown

            except Exception as e:
                print(f"Error: {url}")
                print(e)

    with open("all_pages.txt", "w", encoding="utf-8") as f:
        f.write(all_content)

    print("\nSaved successfully to all_pages.txt")

asyncio.run(main())