import subprocess
import os
import sys
import time


def run_spider():
    """
    Runs the 'amazon' spider using the command line interface.
    """
    # 1. Get paths
    # We need to make sure we are pointing to the inner 'ecomerceStart' folder
    # where scrapy.cfg lives, otherwise Scrapy won't find the settings.
    base_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.join(base_dir, "ecomerceStart")

    print(f"🚀 Starting Scraper... (Project Dir: {project_dir})")

    # 2. Run the command: "scrapy crawl amazon"
    # shell=True is needed on some systems, but passing a list is safer.
    try:
        # We use sys.executable to ensure we use the SAME Python (venv) running this script
        result = subprocess.run(
            [sys.executable, "-m", "scrapy", "crawl", "amazon"],
            cwd=project_dir,  # CRITICAL: Run command *inside* the project folder
            capture_output=True,
            text=True
        )

        # 3. Check results
        if result.returncode == 0:
            print("✅ Scraper finished successfully!")
            print(result.stdout[-500:])  # Print last 500 chars of log
            return True, "Scrape Complete!"
        else:
            print("❌ Scraper failed.")
            print(result.stderr)
            return False, f"Error: {result.stderr}"

    except Exception as e:
        print(f"❌ Exception: {e}")
        return False, str(e)


if __name__ == "__main__":
    # If we run this file directly, just trigger the spider
    run_spider()