import React from "react";
import {
  BrowserRouter as Router,
  Routes,
  Route,
  Navigate,
} from "react-router-dom";
import { AuthProvider, useAuth } from "./contexts/AuthContext";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";
import StudyPlanGenerator from "./pages/StudyPlanGenerator";
import StudyPlanDetail from "./pages/StudyPlanDetail";
import QuizInterface from "./pages/QuizInterface";
import SummarizationTool from "./pages/SummarizationTool";
import LandingPage from "./pages/LandingPage";
import "./App.css";

function PrivateRoute({ children }) {
  const { isAuthenticated } = useAuth();
  return isAuthenticated ? children : <Navigate to="/login" />;
}

function App() {
  return (
    <AuthProvider>
      <Router future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
        <div className="App">
          <Routes>
            <Route path="/" element={<LandingPage />} />
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />
            <Route
              path="/dashboard"
              element={
                <PrivateRoute>
                  <Dashboard />
                </PrivateRoute>
              }
            />
            <Route
              path="/study-plan"
              element={
                <PrivateRoute>
                  <StudyPlanGenerator />
                </PrivateRoute>
              }
            />
            <Route
              path="/study-plan/:planId"
              element={
                <PrivateRoute>
                  <StudyPlanDetail />
                </PrivateRoute>
              }
            />
            <Route
              path="/quiz/:quizId"
              element={
                <PrivateRoute>
                  <QuizInterface />
                </PrivateRoute>
              }
            />
            <Route
              path="/summarize"
              element={
                <PrivateRoute>
                  <SummarizationTool />
                </PrivateRoute>
              }
            />
          </Routes>
        </div>
      </Router>
    </AuthProvider>
  );
}

export default App;
