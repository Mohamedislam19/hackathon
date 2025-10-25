# Hospital Resource Optimization System - Setup Instructions

## Quick Start Guide

### Prerequisites
- Python 3.12
- MySQL Server
- Virtual environment activated (hospital_env)

### Step 1: Configure Environment

1. **Copy the environment template to `.env`**
   ```bash
   copy env_template.txt .env
   ```
   On Linux/Mac:
   ```bash
   cp env_template.txt .env
   ```

2. **Edit `.env` file with your MySQL credentials**
   ```
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=your_password_here
   DB_NAME=hospital_resources
   DB_PORT=3306
   
   SECRET_KEY=your_secret_key_here
   ```

### Step 2: Initialize Database

Run the database initialization script:

```bash
python init_db.py
```

When prompted, enter `y` to insert sample data for testing.

This will:
- Create the `hospital_resources` database
- Create all necessary tables (patients, resources, beds, operating_rooms)
- Insert sample data for demonstration

### Step 3: Start the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

### Step 4: Access the Application

Open your web browser and navigate to:
- **Dashboard**: http://localhost:5000
- **Optimization**: http://localhost:5000/optimize
- **Analytics**: http://localhost:5000/analytics

## Application Features

### 1. Dashboard (`/`)
- Real-time statistics
- Quick actions for common tasks
- Recent patients overview

### 2. Resource Optimization (`/optimize`)
- **Bed Allocation**: AI-powered bed assignment optimization
- **Operating Room Scheduling**: Optimal OR scheduling
- **Staff Assignment**: Efficient staff scheduling

### 3. Analytics (`/analytics`)
- Interactive visualizations using Plotly
- Resource utilization charts
- Patient distribution by department
- Admission trends over time

## API Endpoints

### Resources
- `GET /api/resources` - Get all resources with metrics
- `GET /api/beds` - Get all beds
- `GET /api/operating-rooms` - Get operating room availability

### Patients
- `GET /api/patients` - Get all patients
- `POST /api/add-patient` - Add a new patient

### Optimization
- `POST /api/optimize/beds` - Optimize bed allocation
- `POST /api/optimize/or` - Optimize OR scheduling

### Analytics
- `GET /api/analytics` - Get analytics data
- `GET /api/stats` - Get overall statistics

## Database Schema

### Patients Table
- Stores patient information and status
- Tracks priority, department, admission dates

### Resources Table
- Tracks total capacity and allocation
- Monitors resource utilization

### Beds Table
- Manages bed inventory by department
- Tracks bed availability and assignment

### Operating Rooms Table
- Schedules surgeries
- Tracks OR availability and capacity

## Features

### AI-Powered Optimization
- **Linear Programming (PULP)**: Maximizes priority-weighted allocations
- **Constraint Satisfaction**: Ensures all constraints are met
- **Optimal Resource Utilization**: Balances load across resources

### Visualization
- **Plotly Charts**: Interactive, responsive visualizations
- **Real-time Updates**: Dynamic data refresh
- **Multiple Chart Types**: Bar, line, pie charts

### Modern UI/UX
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Gradient Styling**: Modern, professional appearance
- **Smooth Animations**: Enhanced user experience

## Troubleshooting

### Database Connection Issues

1. **Check MySQL is running**
   ```bash
   # Windows
   net start MySQL80
   
   # Linux/Mac
   sudo service mysql start
   ```

2. **Verify credentials in `.env`**
   
3. **Test connection**
   ```bash
   mysql -u root -p
   ```

### Import Errors

If you encounter import errors:

```bash
pip install -r requirements.txt
```

### Port Already in Use

If port 5000 is busy, modify `.env`:
```
SERVER_PORT=5001
```

## Development

### Project Structure
```
hackathon/
├── app.py                  # Flask application
├── init_db.py             # Database initialization
├── requirements.txt       # Dependencies
├── .env                  # Environment config (create from env_template.txt)
│
├── backend/
│   ├── database.py       # Database operations
│   ├── models.py         # Data models
│   └── optimization.py   # AI algorithms
│
├── templates/
│   ├── base.html         # Base template
│   ├── index.html        # Dashboard
│   ├── optimize.html     # Optimization
│   └── analytics.html    # Analytics
│
├── static/
│   ├── css/
│   │   └── style.css     # Styles
│   └── js/
│       └── main.js       # JavaScript
│
└── hospital_env/         # Virtual environment
```

### Adding New Features

1. **Backend**: Add routes in `app.py`
2. **Database**: Add models in `backend/models.py`
3. **Frontend**: Create templates in `templates/`
4. **Styling**: Update `static/css/style.css`

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please contact the development team.

