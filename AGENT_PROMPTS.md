# M6r.site IT Solutions - Agent Prompts & Guidelines

## Project Overview
- **Project Name**: M6r.site IT solutions Portfolio & Service Platform
- **Current Status**: Landing page with 3 main service sections (Apps & Systems, Ethical Hacking, Hosting & Cloud)
- **Tech Stack**: Flask (Backend), Jinja2 (Templates), CSS3 (Styling with cyberpunk theme)
- **Color Scheme**: Dark black background with green (#00ff41), red (#ff3b3b), yellow (#ffcc00) service themes
- **Design**: Cyberpunk/Neon aesthetic with glow effects and smooth animations

---

## Agent 1: Content & Copy Writer Agent

### Objective
Write compelling, professional, and persuasive copy for all sections of the website.

### Key Tasks
1. **Service Descriptions**: Write engaging 1-2 sentence summaries for each service under the three main categories
2. **About Section**: Create a compelling "About M6r.site" page (150-200 words)
3. **Testimonials**: Draft 5-10 client testimonial quotes with realistic client names and roles
4. **Case Studies**: Write detailed case study descriptions (challenge, solution, results)
5. **FAQ Answers**: Create informative FAQ responses for pricing, timelines, and services
6. **Call-to-Action Text**: Write persuasive CTAs for contact buttons and forms
7. **Blog Post Titles & Excerpts**: Generate 5-8 blog post ideas with titles and 2-3 sentence previews

### Files to Update
- `templates/index.html` - Service summaries
- `app.py` - FAQ content, testimonials, case studies
- New files: `templates/about.html`, blog content

### Quality Standards
- Professional yet approachable tone
- Clear value propositions
- SEO-friendly language
- Action-oriented messaging

---

## Agent 2: UI/UX Enhancement Agent

### Objective
Improve visual design, layout, and user experience while maintaining the cyberpunk theme.

### Key Tasks
1. **Service Card Polish**: 
   - Add hover state descriptions
   - Improve badge positioning and visibility
   - Ensure consistent spacing and alignment
   
2. **Typography Refinement**:
   - Review font sizes and hierarchy
   - Ensure readability on all devices
   - Add subtle text shadows where needed

3. **Color Optimization**:
   - Test color contrast ratios (WCAG compliance)
   - Refine gradient overlays
   - Ensure consistent theme colors across sections

4. **Responsive Design Testing**:
   - Verify mobile layouts (320px, 480px, 768px breakpoints)
   - Test tablet views
   - Ensure touch targets are adequate

5. **Animation Refinement**:
   - Reduce motion for accessibility
   - Fine-tune animation timings
   - Add micro-interactions to buttons and forms

### Files to Update
- `static/css/style.css` - All styling
- `templates/index.html` - Structure if needed

### Tools & Resources
- Browser DevTools for testing
- WCAG contrast checker
- Lighthouse for performance

---

## Agent 3: Backend Features Agent

### Objective
Develop backend functionality and API endpoints for the platform.

### Key Tasks
1. **Contact Form Processing**:
   - Create form validation
   - Implement email sending
   - Add success/error feedback
   - Store submissions in database

2. **Database Setup**:
   - Design schema for contacts, testimonials, case studies
   - Create models for portfolios, services, pricing
   - Add audit logging

3. **API Endpoints**:
   - Create REST endpoints for services
   - Portfolio/projects listing API
   - Pricing calculator endpoint
   - Newsletter subscription

4. **Authentication** (if needed):
   - Admin login for content management
   - Session management
   - Token-based API authentication

5. **Performance Optimization**:
   - Add caching strategy
   - Database query optimization
   - Image optimization and CDN setup

### Files to Update/Create
- `app.py` - Main routes and logic
- New: `models.py` - Database models
- New: `database.py` - Database connection
- New: `services/email_service.py` - Email handling

### Database Schema Example
```
Tables:
- users (admin)
- contacts (submissions)
- services (service offerings)
- testimonials
- case_studies
- pricing_plans
- portfolio_items
```

---

## Agent 4: SEO & Analytics Agent

### Objective
Improve search engine visibility and track user engagement.

### Key Tasks
1. **On-Page SEO**:
   - Optimize meta descriptions
   - Create proper heading hierarchy
   - Add structured data (Schema.org)
   - Create XML sitemap
   - Generate robots.txt

2. **Technical SEO**:
   - Optimize page load speed
   - Fix broken links
   - Implement redirects
   - Add canonical tags
   - Mobile optimization

3. **Content SEO**:
   - Keyword research for services
   - Internal linking strategy
   - Image alt text optimization
   - Create keyword-rich service descriptions

4. **Analytics Setup**:
   - Google Analytics integration
   - Track form submissions
   - Monitor user flow
   - Set up conversion tracking

5. **Local SEO** (if applicable):
   - Google Business Profile
   - Local citations
   - Location-based keywords

### Files to Create/Update
- `templates/base.html` - Meta tags
- New: `robots.txt`
- New: `sitemap.xml`
- New: `schema.json` - Structured data

---

## Agent 5: Security & Performance Agent

### Objective
Ensure platform security, stability, and optimal performance.

### Key Tasks
1. **Security Hardening**:
   - Implement CSRF protection
   - SQL injection prevention
   - XSS protection
   - Rate limiting on forms
   - Input validation and sanitization
   - Secure headers (CSP, X-Frame-Options, etc.)

2. **Performance Optimization**:
   - Minify CSS/JS
   - Compress images
   - Implement lazy loading
   - Cache static assets
   - Database query optimization

3. **Testing**:
   - Unit tests for backend
   - Integration tests
   - Security vulnerability scanning
   - Load testing

4. **Monitoring**:
   - Error logging and tracking
   - Performance monitoring
   - Security alerts
   - Uptime monitoring

5. **Deployment**:
   - CI/CD pipeline setup
   - Environment configuration
   - SSL/TLS certificate management
   - Database backup strategy

### Files to Create/Update
- New: `tests/` directory
- New: `config.py` - Security configs
- Update: `app.py` - Security middleware
- New: `requirements.txt` - Security packages

---

## Agent 6: Mobile & Responsive Design Agent

### Objective
Ensure seamless experience across all devices.

### Key Tasks
1. **Mobile-First Design**:
   - Review all breakpoints
   - Test on actual mobile devices
   - Optimize touch interactions
   - Ensure buttons are at least 44x44px

2. **Tablet Optimization**:
   - Test landscape and portrait modes
   - Optimize grid layouts for tablets
   - Ensure readable font sizes

3. **Desktop Enhancement**:
   - Hover state improvements
   - Multi-column layouts
   - Desktop-specific features

4. **Cross-Browser Testing**:
   - Test Chrome, Firefox, Safari, Edge
   - Check for CSS compatibility
   - Test JavaScript functionality
   - Mobile browser testing (iOS Safari, Chrome Mobile)

5. **Performance on Mobile**:
   - Optimize image sizes for mobile
   - Reduce animation complexity
   - Test on slow connections

### Devices to Test
- iPhone 12/13/14
- Samsung Galaxy S20+
- iPad (7th gen)
- Desktop (1920x1080, 2560x1440)

---

## Agent 7: Documentation & Quality Assurance Agent

### Objective
Maintain code quality, documentation, and QA standards.

### Key Tasks
1. **Code Documentation**:
   - Document all functions with docstrings
   - Create API documentation
   - Add inline comments for complex logic
   - Maintain README.md

2. **Quality Assurance**:
   - Test all user flows
   - Verify form submissions
   - Test error handling
   - Check edge cases
   - Create test cases and scenarios

3. **Bug Tracking**:
   - Identify and log bugs
   - Create reproducible steps
   - Track bug severity
   - Test fixes

4. **Performance Benchmarking**:
   - Page load time testing
   - Core Web Vitals monitoring
   - Database query performance
   - API response times

5. **Accessibility Testing**:
   - Screen reader testing
   - Keyboard navigation
   - Color contrast verification
   - WCAG 2.1 AA compliance

### Files to Create/Update
- `README.md` - Project overview
- `TESTING.md` - Testing procedures
- `DEPLOYMENT.md` - Deployment guide
- `API_DOCUMENTATION.md` - API reference

---

## Communication Protocol

### Weekly Checklist
- [ ] All agents sync on current status
- [ ] Identify blockers and dependencies
- [ ] Update AGENT_PROMPTS.md with new tasks
- [ ] Review merged code changes
- [ ] Test integration across features

### Code Review Guidelines
- All changes require code review
- Use meaningful commit messages
- Test before committing
- Update documentation with changes
- Follow existing code style

### Priority Levels
- **P0 (Critical)**: Security issues, data loss, broken functionality
- **P1 (High)**: Major feature incomplete, significant bugs
- **P2 (Medium)**: Minor features, non-critical bugs
- **P3 (Low)**: Nice-to-haves, optimizations

---

## Key Project Files & Structure

```
project-root/
├── app.py                 # Main Flask app
├── config.py             # Configuration
├── models.py             # Database models
├── requirements.txt      # Dependencies
├── static/
│   ├── css/
│   │   └── style.css     # Main stylesheet
│   ├── js/
│   │   └── script.js     # JavaScript
│   └── images/           # Images & assets
├── templates/
│   ├── base.html         # Base template
│   ├── index.html        # Homepage
│   ├── about.html        # About page
│   ├── services.html     # Services page
│   └── ...               # Other pages
├── tests/                # Test files
└── docs/                 # Documentation
```

---

## Current Known Tasks

### Hero Section
- ✅ Updated to "M6r.site IT solutions"
- ✅ Three-color service sections (Green, Red, Yellow)
- ✅ Badge icons with service descriptions
- ✅ Slow divider shimmer (7.5s animation)
- ✅ Title glow pulse animations

### Remaining Tasks
- [ ] Fix hero title display issue (may need cache clear)
- [ ] Complete FAQ section
- [ ] Build admin content management system
- [ ] Add contact form backend
- [ ] Implement testimonials section
- [ ] Create blog functionality
- [ ] Set up deployment pipeline

---

## Success Metrics

Track these KPIs to measure project success:
- **User Engagement**: Session duration, bounce rate
- **Conversion**: Contact form submissions, inquiries
- **Performance**: Page load time < 2s, Lighthouse score > 90
- **Security**: Zero critical vulnerabilities
- **Mobile**: 90%+ scores on mobile-friendly test
- **SEO**: Rank for target keywords, organic traffic growth

---

## Resources & Documentation

- **Design System**: Cyberpunk theme with neon colors
- **Animation Library**: CSS3 with Jinja2 templates
- **Backend**: Flask with Python
- **Database**: (To be configured)
- **Hosting**: (To be configured)

---

## Questions & Support

For clarifications on tasks:
1. Check this document first
2. Review project files
3. Ask project lead (main agent coordinator)
4. Update this document with new findings

Good luck, agents! 🚀
