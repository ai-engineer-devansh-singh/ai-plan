# How to Run the Backend (Python/Flask)

## Quick Start

### Step 1: Navigate to Backend Directory
```powershell
cd "d:\Projects\Siddhi Project\backend"
```

### Step 2: Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Run the Application
```powershell
python app.py
```

## Complete Setup (First Time)

### 1. Create Virtual Environment (if not exists)
```powershell
cd "d:\Projects\Siddhi Project\backend"
python -m venv venv
```

### 2. Activate Virtual Environment
**Windows PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**
```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Make sure you have a `.env` file in the `backend` directory with:
```env
MONGODB_URI=mongodb+srv://your-connection-string
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret-key
FLASK_ENV=development
FLASK_DEBUG=True
PORT=5000
HOST=0.0.0.0
```

### 5. Run the Server
```powershell
python app.py
```

## Expected Output

When the server starts successfully, you should see:
```
==================================================
Starting AI Study Pal Backend Server...
==================================================
[OK] Connected to MongoDB database: ai-study-pal
[OK] MongoDB initialized successfully

[STARTING] Server starting on http://0.0.0.0:5000
Press Ctrl+C to stop the server

 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server...
 * Running on http://127.0.0.1:5000
```

## Verify Server is Running

Open your browser or use curl:
- Health check: http://localhost:5000/api/health
- Should return: `{"status": "healthy", "message": "AI Study Pal API is running"}`

## Troubleshooting

### Port Already in Use
If port 5000 is already in use:
1. Change `PORT=5001` in `.env` file
2. Or stop the process using port 5000

### MongoDB Connection Error
- Check your MongoDB Atlas connection string
- Verify IP is whitelisted in MongoDB Atlas
- Check network connectivity

### Module Not Found
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt`

### Import Errors
- Verify you're in the `backend` directory
- Check that all files are present (app.py, config.py, etc.)

## Stop the Server

Press `Ctrl+C` in the terminal where the server is running.


