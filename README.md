# Shree Taj Realtor Backend

Django REST API backend for the Shree Taj Realtor real estate website.

## Features

- **Property Management**: CRUD operations for properties with images, amenities, and detailed specifications
- **Township Management**: Manage residential townships with plot information
- **Plot Management**: Handle individual plots within townships
- **Inquiry System**: Capture and manage customer inquiries from the website
- **Admin Panel**: Django admin interface for content management
- **REST API**: Full REST API with filtering, searching, and pagination

## Setup Instructions

### Prerequisites

- Python 3.8+
- pip
- virtualenv (recommended)

### Installation

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser:**
   ```bash
   python manage.py createsuperuser
   ```

6. **Populate sample data (optional):**
   ```bash
   python manage.py populate_sample_data
   ```

7. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

   The API will be available at `http://localhost:8000/api/`
   The admin panel will be available at `http://localhost:8000/admin/`

   `populate_sample_data` is safe to run more than once. It adds 20 illustrative Nagpur property listings for local development and demos; these are sample records, not verified market listings.

## API Endpoints

### Properties
- `GET /api/properties/` - List all properties
- `GET /api/properties/{id}/` - Get property details
- `POST /api/properties/{id}/track_view/` - Track property view

### Townships
- `GET /api/townships/` - List all townships
- `GET /api/townships/{id}/` - Get township details

### Plots
- `GET /api/plots/` - List all plots
- `GET /api/plots/{id}/` - Get plot details

### Inquiries
- `GET /api/inquiries/` - List all inquiries
- `POST /api/inquiries/` - Create new inquiry

## Environment Variables

Create a `.env` file in the backend directory:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
```

## Frontend Integration

The frontend expects the API to be available at the URL specified in `NEXT_PUBLIC_API_URL` environment variable.

## Admin Panel Usage

1. Access the admin panel at `/admin/`
2. Login with superuser credentials
3. Manage Properties, Townships, Plots, and Inquiries
4. Upload images and manage content

## Deployment

For production deployment:

1. Set `DEBUG=False`
2. Configure proper `ALLOWED_HOSTS`
3. Set up a production database (PostgreSQL recommended)
4. Configure static/media file serving
5. Set up proper CORS settings
6. Use a WSGI server like Gunicorn

## API Documentation

The API supports:
- Filtering: `?type=flat&status=active`
- Searching: `?search=pune`
- Ordering: Default ordering by creation date (newest first)
- Pagination: Page-based pagination with 20 items per page