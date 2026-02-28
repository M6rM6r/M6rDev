# M6r.site IT Solutions - API Documentation

## Overview
This document provides comprehensive API documentation for M6r.site IT solutions platform.

**Base URL**: `https://m6r.site/api/`
**Version**: 1.0.0
**Last Updated**: February 7, 2026

---

## Table of Contents
1. [Authentication](#authentication)
2. [Endpoints](#endpoints)
3. [Error Handling](#error-handling)
4. [Rate Limiting](#rate-limiting)
5. [Response Formats](#response-formats)

---

## Authentication

Currently, public endpoints are available without authentication. Admin endpoints will require token-based authentication.

```
Authorization: Bearer {token}
```

---

## Endpoints

### Projects

#### Get All Projects
- **URL**: `/projects`
- **Method**: `GET`
- **Response**: Array of project objects
- **Example**:
```json
{
  "id": 1,
  "title": "wassistant.site",
  "description": "WhatsApp AI Assistant Platform",
  "category": "Web App",
  "image": "url",
  "link": "url",
  "tags": ["Python", "Flask", "AI"]
}
```

### Services

#### Get All Services
- **URL**: `/services`
- **Method**: `GET`
- **Response**: Array of service objects
- **Example**:
```json
{
  "icon": "⚡",
  "title": "Custom Web Apps",
  "description": "Enterprise-grade web applications",
  "summary": "Fast, secure apps tailored to your workflow",
  "features": ["React/Vue.js", "Flask/Django"]
}
```

### Testimonials

#### Get All Testimonials
- **URL**: `/testimonials`
- **Method**: `GET`
- **Response**: Array of testimonial objects
- **Example**:
```json
{
  "id": 1,
  "name": "Ahmed Hassan",
  "role": "CEO, Tech Innovations",
  "text": "Outstanding work!",
  "rating": 5,
  "image": "👨‍💼"
}
```

### Skills

#### Get All Skills
- **URL**: `/skills`
- **Method**: `GET`
- **Response**: Array of skill objects

#### Get Skills by Category
- **URL**: `/skills/category/{category}`
- **Method**: `GET`
- **Parameters**: 
  - `category` (string): Skill category (Backend, Frontend, Database, etc.)
- **Response**: Filtered skills array

#### Get All Categories
- **URL**: `/categories`
- **Method**: `GET`
- **Response**: Array of category names with counts

### Case Studies

#### Get All Case Studies
- **URL**: `/case-studies`
- **Method**: `GET`
- **Response**: Array of case study objects
- **Example**:
```json
{
  "id": 1,
  "title": "E-Commerce Platform Redesign",
  "industry": "Retail",
  "challenge": "Legacy system issues",
  "solution": "Modern React/Flask",
  "result": "60% increase in conversion",
  "technologies": ["React", "Flask", "PostgreSQL"],
  "duration": "4 months",
  "roi": "320% in first year"
}
```

### FAQ

#### Get All FAQ Items
- **URL**: `/faq`
- **Method**: `GET`
- **Response**: Array of FAQ objects

### Pricing

#### Get All Pricing Plans
- **URL**: `/pricing`
- **Method**: `GET`
- **Response**: Array of pricing plan objects

### Statistics

#### Get Portfolio Statistics
- **URL**: `/stats`
- **Method**: `GET`
- **Response**:
```json
{
  "projects_completed": 15,
  "clients_served": 8,
  "years_experience": 3,
  "tech_stack_count": 12,
  "uptime": "99.9%",
  "satisfaction_rate": "98%"
}
```

#### Get Comprehensive Statistics Summary
- **URL**: `/stats/summary`
- **Method**: `GET`
- **Response**: Detailed stats with counts

### Contact Form

#### Submit Contact Form
- **URL**: `/contact`
- **Method**: `POST`
- **Content-Type**: `application/json`
- **Request Body**:
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "message": "I'm interested in your services..."
}
```
- **Response**:
```json
{
  "success": true,
  "message": "Thank you for contacting us!"
}
```

### Newsletter

#### Subscribe to Newsletter
- **URL**: `/newsletter`
- **Method**: `POST`
- **Content-Type**: `application/json`
- **Request Body**:
```json
{
  "email": "user@example.com"
}
```
- **Response**:
```json
{
  "success": true,
  "message": "Successfully subscribed!"
}
```

### Health Check

#### API Health Status
- **URL**: `/health`
- **Method**: `GET`
- **Response**:
```json
{
  "status": "healthy",
  "timestamp": "2026-02-07T12:00:00",
  "version": "1.0.0"
}
```

---

## Error Handling

### Error Response Format
```json
{
  "success": false,
  "message": "Description of the error",
  "error_code": "ERROR_TYPE"
}
```

### Common HTTP Status Codes
- `200 OK`: Successful request
- `400 Bad Request`: Invalid input or validation error
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error
- `503 Service Unavailable`: Server maintenance

---

## Rate Limiting

- Default: 100 requests per minute per IP
- For contact forms: 5 submissions per hour per IP
- Newsletter: 1 subscription per email per 24 hours

---

## Response Formats

All responses are in JSON format with consistent structure:

### Success Response
```json
{
  "success": true,
  "data": {...},
  "message": "Optional success message"
}
```

### Error Response
```json
{
  "success": false,
  "error": "Error message",
  "error_code": "ERROR_CODE"
}
```

---

## Pagination (Future)

When pagination is implemented:
```json
{
  "data": [...],
  "pagination": {
    "page": 1,
    "per_page": 10,
    "total": 100,
    "pages": 10
  }
}
```

---

## Examples

### Get All Projects Using cURL
```bash
curl -X GET https://m6r.site/api/projects \
  -H "Content-Type: application/json"
```

### Submit Contact Form Using JavaScript
```javascript
fetch('/api/contact', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    name: 'John Doe',
    email: 'john@example.com',
    message: 'Your message here'
  })
})
.then(response => response.json())
.then(data => console.log(data));
```

### Subscribe to Newsletter Using Python
```python
import requests

url = 'https://m6r.site/api/newsletter'
data = {'email': 'user@example.com'}

response = requests.post(url, json=data)
print(response.json())
```

---

## Support

For API support and questions:
- Email: www@m6r.site
- Phone: +966 559 707 955
- Status Page: https://m6r.site/api/health
