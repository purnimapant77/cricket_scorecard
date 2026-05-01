# NPL Cricket Scorecard

This is my first Django project. I built this to learn how Django works 
by making something I actually find interesting — cricket.

## What it does

- Lists all the matches with venue, date and result
- Click a match to see the full batting and bowling scorecard
- Shows strike rate and economy rate calculated automatically
- Has a search bar to filter matches by team name
- Match data is added through Django's built in admin panel

## Things I learned building this

- How to create models and run migrations
- ForeignKey relationships between models
- Writing views and passing data to templates
- Template inheritance using base.html
- How Django admin works
- Basic ORM queries like filter and all

## How to run

1. Clone this repo
2. Make a virtual environment and activate it
3. pip install django
4. cd into the scorecard folder
5. python manage.py migrate
6. python manage.py createsuperuser
7. python manage.py runserver
8. Open http://127.0.0.1:8000

## Tech

Python, Django, SQLite, HTML, CSS
