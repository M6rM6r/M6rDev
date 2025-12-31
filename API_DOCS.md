# M6r Portfolio API Documentation

## Overview
Complete RESTful API for the M6r Portfolio website. All endpoints return JSON.

## Base URL
- Development: `http://localhost:5000`
- Production: `https://m6r.site`

## Response Format

### Success Response
```json
{
    "success": true,
    "data": {}
}
```

### Error Response
```json
{
    "error": "Error message",
    "status": 400
}
```

## Authentication
Currently no authentication required. API key authentication coming in v2.0.

---

## Endpoints

### Portfolio Data

#### Get All Projects
```
GET /api/projects
```
Returns array of all portfolio projects.

#### Get All Skills
```
GET /api/skills
```
Returns array of all skills with proficiency levels.

#### Get Portfolio Statistics
```
GET /api/stats
```
Returns portfolio statistics (projects completed, clients, etc).

#### Get Skills by Category
```
GET /api/filter?category=Backend
```
Filter skills by category (Backend, Frontend, Mobile, etc).

#### Get Skill Categories
```
GET /api/categories
```
Returns list of all skill categories and count per category.

### Testimonials & Case Studies

#### Get Testimonials
```
GET /api/testimonials
```
Returns array of client testimonials with ratings.

#### Get Case Studies
```
GET /api/case-studies
```
Returns array of case studies with challenges, solutions, and results.

### Pricing & Services

#### Get Pricing Plans
```
GET /api/pricing
```
Returns available pricing tiers with features and pricing.

#### Get Services
```
GET /api/services
```
Returns all service offerings.

### FAQ

#### Get FAQ
```
GET /api/faq
```
Returns frequently asked questions and answers.

### Contact & Leads

#### Submit Contact Form
```
POST /api/contact
Content-Type: application/json

{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+966-XXXXXXXXX",
    "subject": "Project Inquiry",
    "message": "I have a project..."
}
```
Returns: `{ success: true, message: "Thank you for contacting us!" }`

#### Subscribe to Newsletter
```
POST /api/newsletter
Content-Type: application/json

{
    "email": "subscriber@example.com"
}
```
Returns: `{ success: true, message: "Successfully subscribed!" }`

### Search & Filter

#### Search Portfolio
```
GET /api/search?q=python
```
Query Parameters:
- `q` (required): Search term (minimum 2 characters)

Returns: Projects, services, and skills matching query.

### Analytics

#### Get Analytics Data
```
GET /api/analytics
```
Returns contact form submissions, newsletter subscribers, and project stats.

#### Get Statistics Summary
```
GET /api/stats/summary
```
Returns comprehensive portfolio statistics.

#### Get Admin Dashboard Data
```
GET /admin
```
Returns analytics, recent submissions, and metrics.

#### Export All Data
```
GET /api/admin/export
```
Returns JSON export of all contacts and newsletter subscribers.

### System

#### Health Check
```
GET /api/health
```
Returns: `{ status: "healthy", timestamp: "2024-01-01T00:00:00", version: "1.0.0" }`

---

## Rate Limiting

- Default: 100 requests per hour per IP
- Contact form: 5 submissions per hour per IP
- Newsletter: 3 subscriptions per hour per IP

---

## Error Codes

| Code | Message | Cause |
|------|---------|-------|
| 400 | Bad Request | Missing or invalid parameters |
| 404 | Not Found | Resource doesn't exist |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Server error |

---

## Example Usage

### Get Project Details
```bash
curl "https://m6r.site/api/projects"
```

### Submit Contact Form
```bash
curl -X POST "https://m6r.site/api/contact" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jane Doe",
    "email": "jane@example.com",
    "message": "Let's work together!"
  }'
```

### Search Projects
```bash
curl "https://m6r.site/api/search?q=react"
```

---

## Webhooks (Future)

Planned for v2.0:
- Contact form submissions
- Newsletter subscriptions
- Project inquiries

---

## Pagination (Future)

Planned for v2.0:
- `?page=1&limit=10` for large datasets
- Link headers for navigation

---

## Version History

### v1.0.0 (Current)
- Basic portfolio endpoints
- Contact form API
- Newsletter subscription
- Search and filter
- Analytics and admin endpoints
