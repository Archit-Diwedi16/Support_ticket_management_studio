# Support Ticket Management Studio

A beginner-friendly Python project to manage and maintain support tickets.

## Project Overview

This project aims to build a support ticket management system where users can create, manage, track, and resolve support tickets.

## Tech Stack

- Python
- Pydantic (for data validation)

## Project Structure

```text
Support_ticket_management_studio/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── models/
│       ├── __init__.py
│       └── ticket.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Prerequisites

- Python 3.10 or above
- pip

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Archit-Diwedi16/Support_ticket_management_studio.git
cd Support_ticket_management_studio
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m app.main
```

## Development Status

Currently, the project is in its initial setup phase. Application features will be implemented incrementally through individual development stories.