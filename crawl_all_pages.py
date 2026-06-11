import asyncio
import chromadb
from crawl4ai import AsyncWebCrawler


client = chromadb.PersistentClient(path="./chromadb_data")

collection = client.get_or_create_collection(
    name="mkdigitalmare_all_pages"
)


def chunk_text(text, chunk_size=500):
    return [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]


async def main():

    async with AsyncWebCrawler() as crawler:

        home = await crawler.arun(
            url="https://www.mkdigitalmare.com/"
        )

        links = []

        if "internal" in home.links:
            for link in home.links["internal"]:
                href = link.get("href")

                if href and href.startswith(
                    "https://www.mkdigitalmare.com/"
                ):
                    links.append(href)

        links = list(set(links))

        print(f"\nFound {len(links)} pages\n")

        doc_count = 0

        for count, url in enumerate(links, start=1):
            print(f"\n[{count}/{len(links)}] Crawling: {url}")

            try:
                print(f"Crawling: {url}")

                result = await crawler.arun(url=url)

                content = result.markdown

                chunks = chunk_text(content)

                for chunk in chunks:

                    collection.add(
                        documents=[chunk],
                        ids=[f"doc_{doc_count}"]
                    )

                    doc_count += 1

            except Exception as e:
                print(f"Error: {url}")
                print(e)

        print("\nDone!")
        print(f"Stored {doc_count} chunks")


if __name__ == "__main__":
    asyncio.run(main())