# Bulk Email Sender Project with SendGrid 

A Python-based **bulk email sender** that uses the **SendGrid API** to deliver personalized emails to multiple recipients from a CSV file.

---------------------------------------------------------------------------

## Features
- Reads recipients (`name`, `email`) from a CSV file  
- Personalizes email body with recipient names  
- Randomized delay (2–5 seconds) between sends to reduce spam risk  
- Secure API key management via environment variables  
- Logs success and failure for each email  

---------------------------------------------------------------------------------------------

## Project Structure

- Here’s how the project is organized:
- Bulk_Emails_Project/ –-- main folder
- bulk_email.py –-- the main Python script
- emails.csv –-- the file that holds all the recipient names and email addresses
- README.md –-- this file (project instructions)

---------------------------------------------------------------------------------------------

## Requirements

The following are required: 
- Python 3.9 or newer
- Libraries:
- sendgrid (for sending emails)
- pandas (for reading the CSV file)

All the requirements can be installed by using following command
`pip install sendgrid pandas`

---------------------------------------------------------------------------------------------

## Preparing your CSV file

- Your emails.csv file should look like this (first row is headers):

name,email --- headers
name1,name1@example.com
name2,name2@example.com

---------------------------------------------------------------------------------------------

## Setup before running

- Create a SendGrid account (free tier is fine)
- Generate an API key from SendGrid and keep it safe.
- Verify your sender email inside SendGrid (this must match the from_email in the script).
- Set your API key as an environment variable so you don’t hardcode it in the script:

# You can use following command to set api key
- For Windows (PowerShell):
    `$env:SENDGRID_API_KEY="your_api_key_here`

- for Mac/Linux:
    `export SENDGRID_API_KEY="your_api_key_here`

- check if it's correctly set by using following commands
    `echo $env:SENDGRID_API_KEY`  # windows
    `echo $SENDGRID_API_KEY`      # Mac/Linux

---------------------------------------------------------------------------------------------

## Running the script
- Once your CSV and API key are ready, just run:
        `python bulk_email.py`

- If everything is set up correctly, you’ll see logs like:
    [SUCCESS] Email sent to name1 (name1@example.com)
    [FAILED] Could not send to name2 (name2@example.com) | Error: Unauthorized

---------------------------------------------------------------------------------------------

## Avoiding spam issues

If you notice emails landing in spam (especially with Gmail/Yahoo), here are a few things you can do:
    1. Use your own domain (e.g., me@mydomain.com) instead of a free Gmail/Outlook account.
    2. In SendGrid, set up Domain Authentication (SPF/DKIM).
    3. Personalize your subject line and body a little more.
    4. Avoid trigger words like urgent, free, click here, etc.


