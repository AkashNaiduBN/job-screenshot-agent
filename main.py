import logging
from utils.excel_reader import read_urls
from utils.screenshot import capture_screenshots
from utils.email_sender import send_email
from dotenv import load_dotenv
load_dotenv()
logging.basicConfig(level=logging.INFO)

def main():
    print("Reading Excel file...")

    urls = read_urls("data/option1_job_links.xlsx")
    print(f"Total valid URLs: {len(urls)}")

    print("\nCapturing screenshots...")
    screenshots, failures = capture_screenshots(urls)

    print("\nSending email...")
    send_email(screenshots, failures)

    print("\nDone!")

if __name__ == "__main__":
    main()