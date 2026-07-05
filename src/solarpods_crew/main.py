"""CLI entry point.

Run with:
    python -m solarpods_crew.main
    python -m solarpods_crew.main --product "SolarPods - solar-powered wireless earbuds"
"""

import argparse
import json

from dotenv import load_dotenv

from solarpods_crew.crew import run

DEFAULT_PRODUCT_IDEA = "SolarPods - truly sustainable, solar-powered wireless earbuds"


def main() -> None:
    load_dotenv()

    parser = argparse.ArgumentParser(description="Run the SolarPods marketing crew.")
    parser.add_argument(
        "--product",
        default=DEFAULT_PRODUCT_IDEA,
        help="Short description of the product to launch.",
    )
    args = parser.parse_args()

    result = run(args.product)

    print("\n\n============== 🧠 THE STRUCTURED STRATEGY (PYDANTIC/JSON) ==============\n")
    print(json.dumps(result["brief"], indent=2))

    print("\n\n============== 🧵 THE VIRAL THREAD ==============\n")
    print(result["tweet_thread"])

    print("\n\n============== 🎨 THE PROMOTIONAL ART ==============\n")
    print(result["design"])


if __name__ == "__main__":
    main()
