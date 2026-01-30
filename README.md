# Webhook-repo
##Problem Statement

The goal of this assignment is to build a system that:

Listens to GitHub repository events using GitHub Webhooks

Extracts and stores only the minimal required data

Persists the data in MongoDB

Displays the latest repository activity in a clean UI

Automatically refreshes the UI by polling MongoDB every 15 seconds

The system must handle the following GitHub actions:

####Push

####Pull Request

####Merge 

## Solution Overview

The solution is implemented using two repositories:

### action-repo
A standard GitHub repository used only to generate events (push, pull request, merge).

### webhook-repo (this repository)
A Flask-based application that:

Receives GitHub webhook events

Filters and processes only required fields

Stores structured data in MongoDB

Exposes an API to fetch recent events

Displays the events in a UI that auto-refreshes every 15 seconds

## Application Flow
action-repo (GitHub)
        |
        |  Webhook Events (Push / PR / Merge)
        v
webhook-repo (Flask)
        |
        |  Store minimal event data
        v
MongoDB
        |
        |  Poll every 15 seconds
        v
Web UI

## Supported GitHub Events & Formats
### Push Event
{author} pushed to {to_branch} on {timestamp}
### Pull Request Event
{author} submitted a pull request from {from_branch} to {to_branch} on {timestamp}
### Merge Event
{author} merged branch {from_branch} to {to_branch} on {timestamp}

## MongoDB Schema
All events are stored using the following schema:
{
  "request_id": "string",
  "author": "string",
  "action": "PUSH | PULL_REQUEST | MERGE",
  "from_branch": "string",
  "to_branch": "string",
  "timestamp": "UTC datetime string"
}

## Tech Stack
Backend: Python, Flask
Database: MongoDB
Frontend: HTML, Vanilla JavaScript
Integration: GitHub Webhooks

## Project Structure

webhook-repo/
│
├── app.py              # Flask routes and webhook handler
├── config.py           # MongoDB configuration
├── models.py           # Database operations
├── requirements.txt    # Dependencies
│
├── templates/
│   └── index.html      # UI template
│
└── static/
    └── script.js       # Polling logic (15 seconds)

## Setup Instructions
### 1. Clone the repository
git clone https://github.com/Jsr0303/Webhook-repo
cd Webhook-repo

### 2. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

### 3. Install dependencies
pip install -r requirements.txt

### 4. Start MongoDB
mongod
### 5. Run the application
python app.py

## GitHub Webhook Configuration
Configure the webhook in action-repo:
#### Payload URL
https://<public-url>/webhook/github
#### Content Type
application/json
#### Events Enabled
Push
Pull requests

## UI Behavior
Fetches data from MongoDB via API

Automatically refreshes every 15 seconds

Displays the most recent repository events first

Minimal and clean UI as required

## Related Repository

#### Action Repo (GitHub event generator)
https://github.com/Jsr0303/action-repo
