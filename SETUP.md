# AI Study Pal - Setup Guide

This guide will help you set up the AI Study Pal project on your local machine.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.9+** - [Download Python](https://www.python.org/downloads/)
- **Node.js 16+** - [Download Node.js](https://nodejs.org/)
- **MongoDB** - Choose one:
  - **MongoDB Atlas** (Cloud - Recommended for beginners) - [Sign up](https://www.mongodb.com/cloud/atlas)
  - **MongoDB Community Edition** (Local) - [Download](https://www.mongodb.com/try/download/community)
- **Git** - [Download Git](https://git-scm.com/downloads)

## Step 1: Clone the Repository

```bash
git clone <your-repo-url>
cd ai-study-pal
```

## Step 2: Backend Setup

### 2.1 Create Virtual Environment

```bash
cd backend
python -m venv venv
```

### 2.2 Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 2.3 Install Dependencies

```bash
pip install -r requirements.txt
```

### 2.4 Configure Environment Variables

Create a `.env` file in the `backend` directory:

```env
# MongoDB Configuration
MONGODB_URI=mongodb://localhost:27017/ai-study-pal
# Or for MongoDB Atlas:
# MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/ai-study-pal

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-change-in-production
JWT_SECRET_KEY=your-jwt-secret-key-change-in-production

# Application Configuration
PORT=5000
HOST=0.0.0.0
```

### 2.5 Set Up ML Models Directory

```bash
python setup_ml_models.py
```

**Note:** The application will work without pre-trained models, but with limited functionality. For full functionality:
- Download GloVe embeddings from: https://nlp.stanford.edu/projects/glove/
- Place `glove.6B.100d.txt` in `backend/ml_models/`

### 2.6 Start Backend Server

```bash
python app.py
```

The backend will run on `http://localhost:5000`

## Step 3: Frontend Setup

### 3.1 Install Dependencies

Open a new terminal window:

```bash
cd frontend
npm install
```

### 3.2 Configure API URL

Create a `.env` file in the `frontend` directory:

```env
REACT_APP_API_URL=http://localhost:5000/api
```

### 3.3 Start Frontend Development Server

```bash
npm start
```

The frontend will run on `http://localhost:3000`

## Step 4: Verify Installation

1. Open your browser and navigate to `http://localhost:3000`
2. You should see the landing page
3. Try registering a new account
4. Create a study plan

## Docker Setup (Alternative)

If you prefer using Docker:

```bash
# Build and start all services
docker-compose up --build

# Backend: http://localhost:5000
# Frontend: http://localhost:3000
# MongoDB: localhost:27017
```

## Troubleshooting

### Backend Issues

**MongoDB Connection Error:**
- Verify MongoDB is running (if using local MongoDB)
- Check MongoDB URI in `.env` file
- For MongoDB Atlas, ensure your IP is whitelisted

**Import Errors:**
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

### Frontend Issues

**API Connection Error:**
- Verify backend is running on port 5000
- Check `REACT_APP_API_URL` in frontend `.env`
- Check CORS settings in backend `config.py`

**Module Not Found:**
- Delete `node_modules` and `package-lock.json`
- Run `npm install` again

## Next Steps

1. **Train ML Models** (Optional):
   - Collect training data for quiz difficulty classification
   - Train summarization model with text pairs
   - Save models in `backend/ml_models/`

2. **Populate Database**:
   - Add sample courses and topics
   - Add resource recommendations
   - Add feedback templates

3. **Customize**:
   - Update course templates in `backend/ml_models/study_plan_generator.py`
   - Customize UI in `frontend/src/`
   - Add more features as needed

## Development Tips

- Use MongoDB Compass to view database contents
- Check browser console for frontend errors
- Check terminal for backend logs
- Use Postman or similar tool to test API endpoints

## Support

For issues or questions, refer to the PRD document: `AI-StudyPal-PRD-v2-MongoDB.md`

