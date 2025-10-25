# 🚀 Quick Start Guide

Get your Hospital Resource Optimization System up and running in 5 minutes!

## ⚡ Super Quick Setup

### Windows

```bash
# 1. Configure database
copy env_template.txt .env
# Edit .env with your MySQL password

# 2. Initialize database
python init_db.py
# Press 'y' when prompted

# 3. Start server
start_server.bat
```

### Linux/Mac

```bash
# 1. Configure database
cp env_template.txt .env
# Edit .env with your MySQL password

# 2. Initialize database
python init_db.py
# Press 'y' when prompted

# 3. Start server
chmod +x start_server.sh
./start_server.sh
```

## 🔑 Important: Configure .env First!

Edit `.env` file and set your MySQL password:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=YOUR_MYSQL_PASSWORD_HERE  ← Change this!
DB_NAME=hospital_resources
DB_PORT=3306
```

## 🌐 Access the Application

Once running, open your browser:

- **Dashboard**: http://localhost:5000
- **Optimize Resources**: http://localhost:5000/optimize
- **View Analytics**: http://localhost:5000/analytics

## 📸 Application Preview

### Dashboard Features:
✅ Real-time resource statistics
✅ Quick action buttons
✅ Recent patients table
✅ Beautiful gradient design

### Optimization Features:
✅ AI-powered bed allocation
✅ Operating room scheduling
✅ Staff assignment
✅ Real-time results display

### Analytics Features:
✅ Interactive Plotly charts
✅ Resource utilization graphs
✅ Patient distribution visualization
✅ Admission trends over time

## 🎯 First Steps

1. **View Dashboard** - See current statistics
2. **Try Optimization** - Click "Optimize Now" to see AI in action
3. **Check Analytics** - Explore the interactive charts
4. **Add Patients** - Use API to add test patients

## 🐛 Troubleshooting

### "Error connecting to MySQL"
→ Make sure MySQL is running
→ Check credentials in `.env`
→ Verify MySQL is installed

### "Module not found"
→ Activate virtual environment: `hospital_env\Scripts\activate`

### "Port 5000 already in use"
→ Change port in `.env`:
```env
SERVER_PORT=5001
```

## 📚 Next Steps

Read the full documentation:
- `SETUP_INSTRUCTIONS.md` - Detailed setup guide
- `PROJECT_SUMMARY.md` - Complete feature list
- `README.md` - Project overview

## 🎉 You're All Set!

Your AI-powered hospital resource optimization system is ready to use!

---

**Tip**: Start with the dashboard, then try the optimization feature to see the AI algorithms in action!

