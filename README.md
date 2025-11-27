# Calculator API

A simple FastAPI-based calculator with basic mathematical operations.

## Features

- Addition, Subtraction, Multiplication, Division
- Square Root, Power, Ceiling, Floor
- Percentage calculations
- Both POST (JSON) and GET (URL parameters) endpoints
- Automatic API documentation

## API Documentation

Once deployed, visit `/docs` for interactive Swagger documentation or `/redoc` for alternative documentation.

## Local Development

```bash
pip install -r requirements.txt
python app.py
```

## Deployment

This app is configured for deployment on:
- Heroku
- Railway
- Render
- Vercel

## Endpoints

- `GET /` - API status
- `POST /add` - Add two numbers
- `POST /subtract` - Subtract two numbers
- `POST /multiply` - Multiply two numbers
- `POST /divide` - Divide two numbers
- `POST /sqrt` - Square root
- `POST /power` - Power calculation
- `POST /ceil` - Ceiling
- `POST /floor` - Floor
- `POST /percentage` - Percentage calculation

GET alternatives available for most operations using URL parameters.