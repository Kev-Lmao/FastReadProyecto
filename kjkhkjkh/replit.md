# FastRead - Speed Reading Training Application

## Overview

FastRead is a web-based speed reading training application built with Flask. The application provides interactive lessons and bibliographic resources to help users improve their reading speed and comprehension. It features a clean, modern interface with a dark blue theme and includes structured learning materials organized into lessons and reference materials.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 templates with Flask's built-in templating system
- **UI Framework**: Bootstrap 5 for responsive design and component styling
- **Icon System**: Font Awesome 6.4.0 for consistent iconography
- **Layout Pattern**: Base template inheritance pattern with `base.html` serving as the master template
- **Styling Approach**: Custom CSS with CSS variables for theme consistency, complementing Bootstrap's utility classes

### Backend Architecture
- **Web Framework**: Flask (Python) with a simple route-based structure
- **Application Pattern**: Single-file application architecture in `app.py`
- **Session Management**: Flask sessions with environment-configurable secret key
- **Development Setup**: Debug mode enabled with hot reloading
- **Logging**: Python's built-in logging module configured for debugging

### Navigation Structure
- **Route Organization**: Three main routes serving static content
  - `/` - Landing page with navigation options
  - `/lecciones` - Interactive lessons page
  - `/bibliografias` - Resource and bibliography page
- **URL Generation**: Flask's `url_for()` function for dynamic URL generation

### Design Patterns
- **Template Inheritance**: Consistent layout and navigation across all pages
- **Component-Based UI**: Reusable card components for lessons and bibliography items
- **Responsive Design**: Mobile-first approach with Bootstrap's grid system
- **Theme System**: CSS custom properties for consistent color scheme management

## External Dependencies

### Frontend Libraries
- **Bootstrap 5.3.0**: CSS framework for responsive design and UI components
- **Font Awesome 6.4.0**: Icon library for visual elements and navigation

### Python Packages
- **Flask**: Core web framework for routing and templating
- **Standard Library**: `os` for environment variables, `logging` for debug output

### Development Environment
- **Replit Compatibility**: Configured to run on host `0.0.0.0:5000` for Replit's container environment
- **Environment Variables**: `SESSION_SECRET` for production deployment security
- **Python Version**: Python 3.11
- **Package Manager**: UV (configured via pyproject.toml)
- **Dependencies**: Flask, Gunicorn, Flask-SQLAlchemy, psycopg2-binary, email-validator

### Asset Management
- **CDN Dependencies**: External CDN links for Bootstrap and Font Awesome (no local asset bundling)
- **Static Files**: Custom CSS served from Flask's static file handling system

## Replit Setup (October 2025)

### Running the Application
- **Development**: The app runs via workflow on port 5000 using `python app.py`
- **Production**: Configured for autoscale deployment using Gunicorn
- **Deployment Command**: `gunicorn --bind=0.0.0.0:5000 --reuse-port --chdir=kjkhkjkh app:app`

### Project Structure
- All application files are in the `kjkhkjkh/` directory
- Main app: `kjkhkjkh/app.py`
- Templates: `kjkhkjkh/templates/`
- Static files: `kjkhkjkh/static/css/`

### Notes
- The app is fully functional with three main sections: Home, Lecciones (Lessons), and Bibliografías (Bibliography)
- Lessons include comprehension, speed reading, and mixed exercises with randomized content
- All dependencies are installed and configured for the Replit environment