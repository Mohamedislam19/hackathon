# How to Find Your MySQL Password

## Where to Look for Your MySQL Password:

### Option 1: Check Your MySQL Installation
If you installed MySQL using an installer:
- The password might be saved in a text file in the MySQL folder
- Look in: `C:\Program Files\MySQL\MySQL Server 8.0\`
- Or: `C:\Program Files (x86)\MySQL\`

### Option 2: Common Default Passwords
Try these common passwords:
- **root** (all lowercase)
- **root123**
- **admin**
- **password**
- **(empty)** - just leave it blank

### Option 3: Check if MySQL is Running
Open Task Manager (Ctrl+Shift+Esc) and look for:
- `MySQL` or `mysqld` in the list

If you see it running, you can try connecting without a password.

### Option 4: Try Common Passwords

Most likely scenarios:

**Scenario A: No password set**
```
DB_PASSWORD=
```
(Leave it empty, nothing after the = sign)

**Scenario B: Password is "root"**
```
DB_PASSWORD=root
```

**Scenario C: Password is "root123"**
```
DB_PASSWORD=root123
```

## What to Try:

### Try 1: No Password (Most Common)
In .env, set:
```
DB_PASSWORD=
```
(Don't type anything after the = sign)

### Try 2: Common Password
In .env, set:
```
DB_PASSWORD=root
```

### Try 3: Another Common One
In .env, set:
```
DB_PASSWORD=root123
```

## After Setting the Password:

Save the .env file, then run:
```powershell
hospital_env\Scripts\activate
python init_db.py
```

If it works: ✓ Great! You found the right password!
If it says "Can't connect": Try the next password option

## Quick Decision Tree:

1. **First try**: `DB_PASSWORD=` (empty)
2. **Second try**: `DB_PASSWORD=root`
3. **Third try**: `DB_PASSWORD=root123`
4. **Fourth try**: `DB_PASSWORD=admin`

## Still Can't Figure It Out?

If you can't remember the password:
1. Check if XAMPP/WAMP is installed (those have easy passwords)
2. Look for any MySQL configuration files
3. Try reinstalling MySQL (extreme option)
4. Contact someone who set up MySQL on your computer

