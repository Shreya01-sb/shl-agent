import json
import time
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.shl.com"
CATALOG_URL = "https://www.shl.com/solutions/products/product-catalog/"


def scrape_catalog():

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(CATALOG_URL, headers=headers, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")

    assessments = []

    # ⚠️ Update these selectors if SHL changes its website.
    cards = soup.select("a.product-card")

    for card in cards:

        try:

            name = card.select_one(".product-card__title").get_text(strip=True)

            url = BASE_URL + card["href"]

            detail = requests.get(url, headers=headers, timeout=30)
            detail.raise_for_status()

            dsoup = BeautifulSoup(detail.text, "lxml")

            description = ""

            desc = dsoup.select_one(".product-description")

            if desc:
                description = desc.get_text(" ", strip=True)

            assessments.append(
                {
                    "name": name,
                    "description": description,
                    "skills": "",
                    "test_type": "",
                    "url": url,
                }
            )

            print("Collected:", name)

            time.sleep(1)

        except Exception as e:
            print(e)

    with open("data/catalog.json", "w", encoding="utf-8") as f:
        json.dump(assessments, f, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    scrape_catalog()