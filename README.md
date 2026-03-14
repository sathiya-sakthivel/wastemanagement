# Smart Waste Management System

A professional Flask-based web application for monitoring waste levels in smart city bins using IoT sensors.

## Features

- **Real-time Monitoring**: IoT sensors continuously monitor waste levels in bins
- **Smart Alerts**: Automatic notifications when bins reach critical levels
- **Professional Dashboard**: Interactive charts and tables showing bin status
- **Bin Management**: Add, view, and delete waste bins
- **Responsive Design**: Mobile-friendly interface using Bootstrap
- **RESTful API**: Clean API endpoints for sensor data and dashboard data

## Technology Stack

- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy
- **Frontend**: HTML5, CSS3, JavaScript
- **UI Framework**: Bootstrap 5
- **Charts**: Chart.js
- **Icons**: Font Awesome

## Installation

1. Clone or download the project files
2. Install dependencies:
   ```bash
   pip install flask flask-cors flask-sqlalchemy requests
   ```

## Usage

1. Run the Flask application:
   ```bash
   python app.py
   ```

2. Open your browser and navigate to `http://127.0.0.1:5000`

3. Explore the different pages:
   - **Home** (`/`): Landing page with overview
   - **Dashboard** (`/dashboard`): Real-time monitoring with charts
   - **Manage** (`/manage`): Add and manage waste bins
   - **About** (`/about`): Information about the system

## API Endpoints

### Sensor Data
- `POST /api/sensor-data`: Receive sensor data from IoT devices
  ```json
  {
    "bin_id": 1,
    "level": 75.5
  }
  ```

### Dashboard
- `GET /api/dashboard`: Get all bin data for dashboard display

### Bin Management
- `POST /api/add-bin`: Add a new waste bin
  ```json
  {
    "location": "Park A",
    "capacity": 100
  }
  ```
- `DELETE /api/delete-bin/<bin_id>`: Delete a waste bin

## Testing

Run the included test script to simulate sensor data:
```bash
python test_sensor.py
```

This will send random sensor readings to the API, populating the database with test data.

## Project Structure

```
├── app.py                 # Main Flask application
├── models.py             # Database models
├── test_sensor.py        # Sensor simulation script
├── templates/
│   ├── index.html        # Home page
│   ├── dashboard.html    # Monitoring dashboard
│   ├── manage.html       # Bin management page
│   └── about.html        # About page
├── static/               # Static files (CSS, JS, images)
└── instance/             # Database files
```

## Database Schema

The system uses SQLite with the following main table:

**Bin**
- `id`: Primary key
- `location`: String (bin location)
- `capacity`: Float (maximum capacity in %)
- `current_level`: Float (current fill level in %)
- `last_updated`: DateTime (last sensor reading)

## Status Logic

- **Normal**: Current level < 90%
- **Almost Full**: Current level ≥ 90%
- **Full**: Current level ≥ 100%

## Future Enhancements

- User authentication and authorization
- Email/SMS notifications for alerts
- Historical data analytics
- Route optimization for collection vehicles
- Integration with mapping services
- Mobile app companion

## License

This project is open source and available under the MIT License.