# Job Tracker

A full stack job application tracker that lets you save jobs from LinkedIn/Indeed with one click and manage them from a clean dashboard.

## Overview

Built this to solve a real problem — losing track of jobs I applied to. Instead of spreadsheets, I built a proper full stack app with a Chrome extension that saves jobs automatically while browsing.

## Tech Stack

**Backend**
- Python / Django REST Framework
- JWT Authentication (SimpleJWT)
- SQLite (development)

**Frontend**
- React
- CSS

**Extension**
- Chrome Extension (Manifest V3)
- JavaScript

## Features

- **One click save** — Chrome extension detects company name and URL automatically from job pages
- **JWT Authentication** — secure login, each user only sees their own data
- **Status tracking** — mark applications as In Progress, Completed, or Cancelled
- **Filter dashboard** — filter applications by status
- **Stats overview** — see total, in progress, completed, and cancelled counts at a glance
- **Register and login** — full user authentication from the frontend


## Setup

### Prerequisites
- Python 3.11+
- Node.js 18+
- Chrome browser

### Backend

```bash
cd backend

# create virtual environment
python -m venv .venv
.venv\Scripts\activate

# install dependencies
pip install -r requirements.txt

# run migrations
python manage.py migrate

# create superuser
python manage.py createsuperuser

# start server
python manage.py runserver
```

### Frontend

```bash
cd frontend
npm install
npm start
```

Open `http://localhost:3000`

### Chrome Extension

1. Open Chrome and go to `chrome://extensions/`
2. Enable **Developer Mode** (top right)
3. Click **Load Unpacked**
4. Select the `extension/` folder

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/register/` | Register new user |
| POST | `/api/token/` | Login and get JWT token |
| POST | `/api/token/refresh/` | Refresh access token |
| GET | `/api/applications/` | List your applications |
| POST | `/api/applications/` | Create application |
| PATCH | `/api/applications/:id/` | Update status |
| DELETE | `/api/applications/:id/` | Delete application |

## How It Works

Chrome Extension

↓ grabs URL + company name from page title

↓ sends POST with JWT token

Django API

↓ verifies token → sets user automatically

↓ saves to database

React Frontend

↓ fetches applications with JWT token

↓ displays with filter and status controls

