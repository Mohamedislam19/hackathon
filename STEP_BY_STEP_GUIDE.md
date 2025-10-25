# 🚀 Step-by-Step Setup Guide

Follow these steps in order to get your Hospital Resource Optimization System running.

## 📋 Step 1: Configure Environment File

**YOU NEED TO EDIT THE .env FILE WITH YOUR MySQL PASSWORD**

1. The `.env` file already exists in your project
2. Open it with Notepad or any text editor
3. Find this line: `DB_PASSWORD=your_password_here`
4. Replace `your_password_here` with your actual MySQL password

**Example:**
```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=MyPassword123    ← Change this to your actual MySQL password
DB_NAME=hospital_resources
DB_PORT=3306
```

**How to edit:**
- Right-click on `.env` file
- Select "Open with" → Notepad
- Change the password
- Save and close

---

## 📋 Step 2: Activate Virtual Environment

Open PowerShell in your project folder and run:

```powershell
hospital_env\Scripts\activate
```

You should see `(hospital_env)` appear at the beginning of your prompt.

**If this doesn't work, try:**
```powershell
.\hospital_env\Scripts\activate.ps1
```

---

## 📋 Step 3: Initialize the Database

Still in PowerShell (with virtual environment activated), run:

```powershell
python init_db.py
```

When prompted, type `y` and press Enter to insert sample data.

**What this does:**
- Creates the `hospital_resources` database in MySQL
- Creates all necessary tables (patients, resources, beds, operating_rooms)
- Inserts sample data for demonstration

---

## 📋 Step 4: Start the Flask Server

**Option A: Using the batch file (Windows)**

Double-click on `start_server.bat` in File Explorer, OR run in PowerShell:

```powershell
.\start_server.bat
```

**Option B: Manual command (Recommended for learning)**

In PowerShell with virtual environment activated:

```powershell
python app.py
```

You should see output like:
```
 * Running on http://127.0.0.1:5000
```

---

## 📋 Step 5: Access the Application

Open your web browser and go to:

**http://localhost:5000**

You should see the beautiful dashboard!

---

## ✅ What You Should See

### Dashboard (Homepage)
- Statistics cards showing total patients, beds, utilization
- Recent patients table
- Quick action buttons

### Try These:
1. Click "Optimize Now" button
2. Click "Optimize" tab in navigation
3. Click "Analytics" tab in navigation

---

## 🐛 Troubleshooting Common Issues

### Issue 1: "Can't connect to MySQL"

**Solution:**
1. Make sure MySQL server is running
2. Check your password in `.env` is correct
3. Try testing the connection:
   ```powershell
   mysql -u root -p
   ```
4. If MySQL is not installed, download it from: https://dev.mysql.com/downloads/

### Issue 2: "Module not found"

**Solution:**
Make sure you activated the virtual environment:
```powershell
hospital_env\Scripts\activate
```

### Issue 3: "Port already in use"

**Solution:**
Edit `.env` file and change the port:
```env
SERVER_PORT=5001
```

### Issue 4: "start_server.bat is not recognized"

**Solutions:**
1. **Double-click it** in File Explorer (Windows Explorer)
2. Or run manually in PowerShell:
   ```powershell
   python app.py
   ```

### Issue 5: Database initialization fails

**Solution:**
1. Make sure MySQL is running
2. Check your MySQL password in `.env`
3. Verify MySQL user has permissions to create databases

---

## 🎯 Testing the System

### Test 1: Dashboard Loads
- Go to http://localhost:5000
- You should see statistics and patient table

### Test 2: Optimization Works
- Click "Optimize" in navigation
- Click "Bed Allocation" tab
- Click "Optimize Bed Allocation" button
- You should see results

### Test 3: Analytics Displays
- Click "Analytics" in navigation
- You should see charts loading

### Test 4: API Endpoints
- Open: http://localhost:5000/api/patients
- You should see JSON data

---

## 📝 Quick Command Reference

```powershell
# Activate virtual environment
hospital_env\Scripts\activate

# Initialize database
python init_db.py

# Start the server
python app.py

# Or use the batch file
.\start_server.bat
```

---

## 🎓 Understanding the Project

### Pages:
- **/** - Dashboard (main page)
- **/optimize** - Resource optimization with AI
- **/analytics** - Data visualization and charts

### API Endpoints:
- `/api/patients` - Get all patients
- `/api/resources` - Get all resources
- `/api/optimize/beds` - Optimize bed allocation (POST)
- `/api/stats` - Get statistics

### Files:
- `app.py` - Main Flask application
- `init_db.py` - Database setup
- `backend/` - Backend logic (database, optimization, models)
- `templates/` - HTML pages
- `static/` - CSS and JavaScript

---

## 🚀 Next Steps After Running

1. **Explore the Dashboard** - See the statistics and patient list
2. **Try Optimization** - Click "Optimize Now" to see AI in action
3. **View Analytics** - Check out the interactive charts
4. **Add Patients** - Use the API to add test patients
5. **Customize** - Modify the UI or add features

---

## 💡 Tips

- Keep the terminal/PowerShell open while the server is running
- Press `Ctrl+C` in the terminal to stop the server
- The server auto-reloads when you make code changes
- Use http://localhost:5000 (not 127.0.0.1)
- Check the terminal for error messages

---

## 🎉 Success Criteria

You're successfully set up when:
1. ✅ You can access http://localhost:5000
2. ✅ You see the dashboard with data
3. ✅ Optimization page shows results
4. ✅ Analytics page displays charts

---

**Need help? Check the error messages in the terminal!**

