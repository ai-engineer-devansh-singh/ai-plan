# AI Study Pal - Project Structure

## Directory Overview

```
ai-study-pal/
├── backend/                 # Flask backend application
│   ├── app.py              # Flask app entry point
│   ├── config.py           # Configuration settings
│   ├── database.py         # MongoDB connection
│   ├── requirements.txt    # Python dependencies
│   ├── models/             # MongoDB document models
│   │   ├── user.py
│   │   ├── course.py
│   │   ├── study_plan.py
│   │   └── quiz.py
│   ├── routes/             # API route handlers
│   │   ├── auth.py
│   │   ├── study_plans.py
│   │   ├── quizzes.py
│   │   ├── summarization.py
│   │   ├── resources.py
│   │   └── dashboard.py
│   ├── ml_models/          # Machine learning models
│   │   ├── study_plan_generator.py
│   │   ├── quiz_generator.py
│   │   ├── summarizer.py
│   │   └── feedback_generator.py
│   ├── utils/              # Utility functions
│   │   └── auth.py
│   ├── init_db.py         # Database initialization script
│   └── setup_ml_models.py # ML models setup script
│
├── frontend/               # React frontend application
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/     # Reusable React components
│   │   ├── pages/          # Page components
│   │   │   ├── LandingPage.js
│   │   │   ├── Login.js
│   │   │   ├── Register.js
│   │   │   ├── Dashboard.js
│   │   │   ├── StudyPlanGenerator.js
│   │   │   ├── QuizInterface.js
│   │   │   └── SummarizationTool.js
│   │   ├── contexts/      # React contexts
│   │   │   └── AuthContext.js
│   │   ├── services/       # API service functions
│   │   │   └── api.js
│   │   ├── App.js          # Main app component
│   │   ├── App.css
│   │   └── index.js        # React entry point
│   ├── package.json
│   ├── tailwind.config.js
│   └── postcss.config.js
│
├── docker-compose.yml      # Docker setup
├── README.md               # Main README
├── SETUP.md                # Setup guide
└── PROJECT_STRUCTURE.md    # This file
```

## Backend Structure

### Models (`backend/models/`)
- **user.py**: User authentication and profile management
- **course.py**: Course information and management
- **study_plan.py**: Study plan creation and tracking
- **quiz.py**: Quiz generation and attempt tracking

### Routes (`backend/routes/`)
- **auth.py**: Registration and login endpoints
- **study_plans.py**: Study plan CRUD operations
- **quizzes.py**: Quiz generation and submission
- **summarization.py**: Text summarization endpoints
- **resources.py**: Resource recommendation endpoints
- **dashboard.py**: Dashboard data aggregation

### ML Models (`backend/ml_models/`)
- **study_plan_generator.py**: Generates personalized study plans
- **quiz_generator.py**: Generates quizzes with difficulty classification
- **summarizer.py**: Text summarization using NLP
- **feedback_generator.py**: Personalized feedback generation

## Frontend Structure

### Pages (`frontend/src/pages/`)
- **LandingPage.js**: Homepage with feature overview
- **Login.js**: User login form
- **Register.js**: User registration form
- **Dashboard.js**: Main dashboard with stats and active plans
- **StudyPlanGenerator.js**: Multi-step form to create study plans
- **QuizInterface.js**: Interactive quiz taking interface
- **SummarizationTool.js**: Text summarization tool

### Services (`frontend/src/services/`)
- **api.js**: Axios-based API client with authentication

### Contexts (`frontend/src/contexts/`)
- **AuthContext.js**: Authentication state management

## Database Collections

1. **users**: User accounts and preferences
2. **courses**: Course information
3. **study_plans**: Generated study plans
4. **quizzes**: Generated quizzes
5. **quiz_attempts**: User quiz attempts and scores
6. **topics**: Topic information
7. **resources**: Study resource recommendations
8. **summarizations**: Text summarization history
9. **feedback_templates**: Feedback message templates
10. **user_progress**: User progress tracking

## Key Files

- **backend/app.py**: Flask application initialization
- **backend/config.py**: Configuration management
- **backend/database.py**: MongoDB connection and indexing
- **frontend/src/App.js**: React router and route definitions
- **docker-compose.yml**: Multi-container Docker setup

## API Endpoints

All API endpoints are prefixed with `/api`:

- `/api/auth/register` - User registration
- `/api/auth/login` - User login
- `/api/study-plans` - Study plan operations
- `/api/quizzes` - Quiz operations
- `/api/summarize` - Text summarization
- `/api/resources` - Resource recommendations
- `/api/dashboard` - Dashboard data

See PRD document for complete API documentation.

