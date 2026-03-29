# Job Screenshot Agent

## Overview

This project is an automation pipeline that processes job URLs and performs end to end screenshot capture and delivery. It is built using **Python** and **Playwright**, and simulates a real-world agent that handles both successful and failed web interactions gracefully.

I chose this approach because I already have experience working with **LLMs and AI based workflows**, so I wanted to explore browser automation. I have previously used **Selenium** and had basic familiarity with **Playwright**, so I used this opportunity to deepen my understanding of modern automation tools.

## What This Project Does

- Reads job URLs from an Excel file  
- Automates browser interaction using Playwright  
- Captures full page screenshots  
- Handles failures (broken links, restricted sites) gracefully  
- Sends screenshots via email with a summary report  


## Tech Stack

- Python  
- Playwright  
- OpenPyXL  
- SMTP (Gmail)  
- Python Dotenv  


## Project Workflow

1. Read URLs from Excel  
2. Validate and filter valid URLs  
3. Open each URL in a headless browser  
4. Capture full-page screenshot  
5. Handle failures without stopping execution  
6. Send email with screenshots and failure summary  


## Setup & Run (Single Flow)

```bash
# Clone the repository
git clone <https://github.com/AkashNaiduBN/job-screenshot-agent>
cd job_screenshot_agent

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install

# Create .env file and add credentials

# EMAIL_USER=your_email@gmail.com
# EMAIL_PASS=your_app_password
# EMAIL_TO=receiver_email@gmail.com

# Place Excel file inside:
# data/option1_job_links.xlsx

# Run the project
python main.py


## Output

Screenshots are saved in screenshots/ folder
Email is sent with:
All successful screenshots
Summary of failed URLs


## Error Handling

Each URL is processed independently
Invalid or broken URLs (e.g., DNS failure) are logged
Some sites like LinkedIn may block automation
The program continues execution without crashing

## Demo Video

(https://drive.google.com/file/d/1H6uqkI3H5OYGqYeXBfmtYhxnljVUMpHs/view?usp=sharing)

## Conclusion

This project demonstrates a reliable automation pipeline that handles real world failures and web restrictions while maintaining clean structure and robustness.