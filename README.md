# AI Study Pal - Intelligent Educational Study Assistant

A web-based, AI-powered educational study assistant designed for college students to optimize learning outcomes through intelligent study planning, personalized content generation, and automated assessment.

## Features

- **AI-Generated Study Plans**: Personalized study schedules based on course, exam date, and available hours
- **Automated Quiz System**: Subject-specific quizzes with difficulty classification using ML
- **Intelligent Text Summarization**: Neural network-based summarization of lecture notes and textbooks
- **AI Motivational Feedback**: Personalized encouragement based on performance
- **Resource Suggestion System**: ML-powered recommendations for study materials
- **Calendar Integration**: Download study plans as PDF, CSV, or ICS format

## Tech Stack

### Backend
- **Framework**: Flask (Python 3.9+)
- **Database**: MongoDB
- **ML Libraries**: scikit-learn, Keras/TensorFlow, NLTK
- **Authentication**: JWT (PyJWT)

### Frontend
- **Framework**: React.js
- **Styling**: Tailwind CSS
- **HTTP Client**: Axios

## Project Structure

```
ai-study-pal/
├── backend/
│   ├── app.py                 # Flask application entry point
│   ├── config.py              # Configuration settings
│   ├── models/                # MongoDB document models
│   ├── routes/                # API route handlers
│   ├── ml_models/             # ML model training and inference
│   ├── utils/                 # Utility functions
│   └── requirements.txt       # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── pages/             # Page components
│   │   ├── services/          # API service functions
│   │   └── App.js             # Main app component
│   └── package.json           # Node dependencies
├── docker-compose.yml         # Docker setup
└── README.md                  # This file
```

## Prerequisites

- Python 3.9+
- Node.js 16+
- MongoDB (local or MongoDB Atlas account)
- Git

## Quick Start

### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file (copy from .env.example)
cp .env.example .env
# Edit .env with your MongoDB URI and SECRET_KEY

# Run the application
python app.py
```

Backend will run on `http://localhost:5000`

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

Frontend will run on `http://localhost:3000`

### MongoDB Setup

#### Option 1: MongoDB Atlas (Cloud)
1. Sign up at https://www.mongodb.com/cloud/atlas
2. Create a free cluster
3. Get connection string
4. Add to `.env` file as `MONGODB_URI`

#### Option 2: Local MongoDB
1. Install MongoDB locally
2. Start MongoDB service
3. Use connection string: `mongodb://localhost:27017/ai-study-pal`

## Environment Variables

Create a `.env` file in the `backend` directory:

```env
MONGODB_URI=mongodb+srv://user:password@cluster.mongodb.net/ai-study-pal
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-key-here
FLASK_ENV=development
FLASK_DEBUG=True
```

## API Endpoints

- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `POST /api/study-plans` - Generate study plan
- `POST /api/quizzes` - Generate quiz
- `POST /api/summarize` - Summarize text
- `GET /api/resources` - Get resource recommendations
- `GET /api/dashboard` - Get dashboard data

See PRD document for complete API documentation.

## Development

### Running Tests

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

### Docker Setup

```bash
# Build and run with Docker Compose
docker-compose up --build
```

## License

This project is part of a Bachelor's Capstone Project.

## Contributing

This is an academic project. For questions or issues, please refer to the PRD document.

