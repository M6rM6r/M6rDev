# m6r.site - Professional Software Portfolio

Advanced portfolio platform for M6r's software development services with cyberpunk aesthetic.

## Features

✅ **Full-Stack Implementation**
- Python Flask backend with RESTful APIs
- Modern HTML5, CSS3, JavaScript frontend
- Responsive mobile-first design
- Contact form with persistence

✅ **Technical Stack**
- **Backend**: Flask, Python
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Features**: Portfolio gallery, skills matrix, testimonials, statistics
- **APIs**: RESTful endpoints for projects, skills, stats, contact

✅ **Professional Features**
- Complete project portfolio with pricing
- Detailed skills showcase with proficiency levels
- Client testimonials with ratings
- Statistics dashboard (projects, clients, experience)
- Dynamic contact form with email logging
- Multiple service offerings with feature lists
- About page with comprehensive background

✅ **Design & UX**
- Green cyberpunk theme (customizable colors)
- Pure black background for premium feel
- Dark purple accents for contrast
- Smooth animations and transitions
- Touch-optimized interface
- Mobile-responsive layouts
- SEO-optimized structure

## Project Structure

```
m6r-portfolio/
├── app.py                 # Flask backend + data
├── requirements.txt       # Dependencies
├── contacts.json          # Contact submissions
├── .gitignore            # Git ignore rules
├── templates/
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   ├── about.html        # About page
│   └── project.html      # Project detail
└── static/
    ├── css/
    │   └── style.css     # Cyberpunk styling
    └── js/
        └── script.js     # Interactivity
```

## Installation & Setup

### Requirements
- Python 3.8+
- pip

### Steps

1. **Clone/Setup**
```bash
cd your-project-folder
```

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure**
Edit `app.py` portfolio data:
```python
PORTFOLIO = {
    'name': 'M6r',
    'title': 'Softwares Production',
    'email': 'your-email@example.com',
    'phone': '+966-XXXXXXXXX',
    # ... customize data
}
```

4. **Run Server**
```bash
python app.py
```

5. **Access**
Navigate to `http://localhost:5000`

## API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Home page |
| `/about` | GET | About page |
| `/project/<id>` | GET | Project detail |
| `/api/projects` | GET | All projects JSON |
| `/api/skills` | GET | Skills data |
| `/api/stats` | GET | Statistics |
| `/api/contact` | POST | Submit contact form |

## Customization

### Add Projects
```python
{
    'id': 6,
    'title': 'Your Project',
    'description': 'Description',
    'category': 'Web App',
    'image': 'url-to-image',
    'link': 'project-url',
    'tags': ['Python', 'Flask'],
    'price': '999 SAR',  # Optional
    'available_for': ['Individuals', 'Companies']  # Optional
}
```

### Add Skills
```python
{'name': 'Skill Name', 'level': 85, 'category': 'Category'}
```

### Update Colors
Edit CSS variables in `style.css`:
```css
:root {
    --primary-green: #00ff41;
    --purple-accent: #6600ff;
    --dark-purple: #1a0033;
}
```

## Features in Detail

### Contact Form
- Real-time validation
- JSON logging to `contacts.json`
- Success/error feedback
- Mobile-friendly interface

### Skills Display
- Progress bars with animation
- Category filtering
- Proficiency levels
- Smooth scroll animations

### Portfolio Gallery
- Hover overlay effects
- Category tags
- Pricing display
- Call-to-action buttons

### Responsive Design
- Mobile: 480px breakpoint
- Tablet: 768px breakpoint
- Desktop: Full experience
- Touch-friendly buttons

## Technologies Used

**Backend**
- Flask 2.3.3
- Python 3.8+
- JSON data persistence

**Frontend**
- HTML5 semantic markup
- CSS3 Grid & Flexbox
- Vanilla JavaScript (no jQuery)
- Intersection Observer API

**DevOps**
- Git version control
- .gitignore configuration
- Environment variables support

## Performance Optimizations

✅ Minimal dependencies
✅ No external JavaScript libraries
✅ CSS-based animations
✅ Image lazy loading ready
✅ Mobile-first responsive design
✅ Efficient API endpoints

## SEO Features

✅ Meta descriptions
✅ Semantic HTML
✅ Open Graph tags
✅ Structured data ready
✅ Mobile-friendly design
✅ Fast page load

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS Safari, Chrome Mobile)

## Deployment

### Local Development
```bash
python app.py
```

### Production (Gunicorn)
```bash
pip install gunicorn
gunicorn app:app
```

### Heroku Deployment
1. Add `Procfile`:
```
web: gunicorn app:app
```

2. Deploy:
```bash
git push heroku main
```

## Analytics & Tracking

Contact submissions are logged to `contacts.json` with:
- Timestamp
- Name
- Email
- Message

## Maintenance

### Update Portfolio
Edit `PORTFOLIO` dictionary in `app.py`

### Monitor Contacts
Check `contacts.json` for submissions

### Customize Styling
Modify `static/css/style.css` CSS variables

## Future Enhancements

- Database integration (SQLite/PostgreSQL)
- Admin panel for managing content
- Email notifications for contacts
- Blog/Articles section
- Case studies with detailed write-ups
- Client success metrics
- Service booking system
- Payment integration
- Analytics dashboard
- CMS integration

## License

Personal portfolio. Use as template for your own portfolio.

## Support

For customizations or issues, modify files and restart server.

---

**Version**: 1.0.0  
**Last Updated**: December 2025  
**Author**: M6r - Softwares Production

