import json

from app.catalog_cleaner import (
    clean_catalog,
    save_clean_catalog,
)


RAW_PATH = "data/shl_catalog_raw.json"

CLEAN_PATH = "data/shl_catalog_clean.json"


def main() -> None:
    with open(RAW_PATH, "r", encoding="utf-8") as file:
        raw_catalog = json.load(file)

    clean = clean_catalog(raw_catalog)

    save_clean_catalog(
        catalog=clean,
        output_path=CLEAN_PATH,
    )

    print(
        f"Saved {len(clean)} cleaned products "
        f"to {CLEAN_PATH}"
    )


if __name__ == "__main__":
    main()