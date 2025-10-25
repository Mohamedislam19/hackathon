# Hospital Resource Optimization System

A modern, AI-powered full-stack web application for optimizing hospital resource allocation including beds, operating rooms, equipment, and staff scheduling.

## Features

- 🤖 **AI-Powered Optimization**: Uses linear programming (PULP) and constraint optimization (OR-Tools) to allocate resources efficiently
- 📊 **Real-time Analytics**: Interactive dashboards with Plotly visualizations
- 🏥 **Multi-Resource Management**: 
  - Bed allocation optimization
  - Operating room scheduling
  - Staff assignment optimization
  - Equipment utilization
- 📱 **Responsive Design**: Modern, mobile-friendly UI
- 🔒 **Secure**: Environment-based configuration with .env file

## Tech Stack

### Backend
- Flask 3.1.2 (Python web framework)
- MySQL (Database)
- PULP (Linear programming)
- OR-Tools (Constraint optimization)
- Scikit-learn (Machine learning)

### Frontend
- HTML5, CSS3, JavaScript
- Plotly.js (Interactive visualizations)
- Modern responsive design

### Data Science
- NumPy, Pandas (Data manipulation)
- Matplotlib, Seaborn (Data visualization)
- Plotly (Interactive charts)

## Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd hackathon
```

2. **Activate virtual environment**
```bash
# Windows
hospital_env\Scripts\activate

# Linux/Mac
source hospital_env/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
- Create a `.env` file in the root directory
- Update database credentials:
```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=hospital_resources
```

5. **Initialize database**
```bash
python init_db.py
```

6. **Run the application**
```bash
python app.py
```

7. **Access the application**
Open your browser and navigate to: `http://localhost:5000`

## Project Structure

```
hackathon/
├── app.py                  # Flask application
├── init_db.py             # Database initialization
├── requirements.txt       # Python dependencies
├── .env                  # Environment configuration
├── .gitignore            # Git ignore file
│
├── backend/
│   ├── __init__.py
│   ├── database.py       # Database connection & queries
│   ├── models.py         # Data models
│   └── optimization.py   # AI optimization algorithms
│
├── static/
│   ├── css/
│   │   └── style.css     # Custom styles
│   ├── js/
│   │   └── main.js       # Frontend JavaScript
│   └── images/           # Images and assets
│
└── templates/
    ├── index.html        # Main dashboard
    ├── optimize.html     # Resource optimization
    └── analytics.html    # Analytics and reports
```

## Usage

### 1. Resource Dashboard
View real-time resource availability and utilization metrics.

### 2. Optimize Resources
Input current patient demands and constraints to get AI-generated optimal resource allocation.

### 3. Analytics
Explore historical data, trends, and performance metrics through interactive charts.

## API Endpoints

- `GET /api/resources` - Get all resources
- `POST /api/optimize` - Optimize resource allocation
- `GET /api/analytics` - Get analytics data
- `POST /api/add-patient` - Add new patient
- `POST /api/update-resource` - Update resource status

## Optimization Algorithms

### Bed Allocation
- Minimizes patient waiting time
- Maximizes bed utilization
- Considers patient priority and medical requirements

### Operating Room Scheduling
- Schedules surgeries based on:
  - Surgeon availability
  - Equipment requirements
  - Patient priority
  - Room capacity

### Staff Assignment
- Optimizes staff scheduling
- Balances workload
- Considers skills and certifications

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Authors

Hospital Resource Optimization Team

