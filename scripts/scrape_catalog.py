from app.scraper import scrape_catalog, save_raw_catalog

OUTPUT_PATH = "data/shl_catalog_raw.json"


def main() -> None:
    products = scrape_catalog()
    save_raw_catalog(products, OUTPUT_PATH)
    print(f"Saved {len(products)} raw products to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
