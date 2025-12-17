# IPL Analytics Dashboard

Django project analyzing IPL cricket data with ORM queries and Highcharts visualizations.

## Features

- IPL matches & deliveries data import via custom management command with atomic transactions
- 4 JSON APIs using Django ORM:
  - Matches played per season
  - Team wins per season  
  - Extra runs conceded per team (2016)
  - Top 10 economical bowlers (2015)
- 4 interactive Highcharts visualizations

## Setup

Clone & setup

```bash
git clone <repo>

cd ipl-analytics

python -m venv venv

source venv/bin/activate # Linux/Mac

venv\Scripts\activate # Windows
```

```bash
pip install django

python manage.py migrate
```

Import IPL data (place `matches.csv` & `deliveries.csv` in `ipl/data/`)

```bash
python manage.py load_ipl
```

Run server

```bash
python manage.py runserver
```

## Endpoints

**Home**: `http://localhost:8000/`  
**Charts & JSON APIs** accessible from home page

## Project Structure

```text
ipl_project/
├── manage.py
├── ipl/
│ ├── models.py (Match, Delivery)
│ ├── views.py (4 JSON APIs + 4 chart views)
│ ├── urls.py
│ ├── management/commands/load_ipl.py
│ └── templates/ipl/ (Highcharts HTML)
└── ipl_project/settings.py
```

## Data Requirements

Place `matches.csv` and `deliveries.csv` in `ipl/data/` before running `load_ipl`.

**Project Status**: ✅ Complete
