import React from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';

function LandingPage() {
  const { isAuthenticated } = useAuth();

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Hero Section */}
      <div className="container mx-auto px-4 py-16">
        <div className="text-center mb-16">
          <h1 className="text-5xl font-bold text-gray-900 mb-4">
            Ace Your College Courses with AI-Powered Study Plans
          </h1>
          <p className="text-xl text-gray-600 mb-8">
            Study smarter, not harder. Personalized for your college classes.
          </p>
          {!isAuthenticated && (
            <Link
              to="/register"
              className="inline-block bg-indigo-600 text-white px-8 py-3 rounded-lg text-lg font-semibold hover:bg-indigo-700 transition"
            >
              Create Your First Study Plan
            </Link>
          )}
          {isAuthenticated && (
            <Link
              to="/dashboard"
              className="inline-block bg-indigo-600 text-white px-8 py-3 rounded-lg text-lg font-semibold hover:bg-indigo-700 transition"
            >
              Go to Dashboard
            </Link>
          )}
        </div>

        {/* Features */}
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8 mt-16">
          <div className="bg-white p-6 rounded-lg shadow-md">
            <div className="text-4xl mb-4">📚</div>
            <h3 className="text-xl font-semibold mb-2">AI Study Plans</h3>
            <p className="text-gray-600">
              Personalized study schedules based on your course, exam date, and available time.
            </p>
          </div>

          <div className="bg-white p-6 rounded-lg shadow-md">
            <div className="text-4xl mb-4">📝</div>
            <h3 className="text-xl font-semibold mb-2">Smart Quizzes</h3>
            <p className="text-gray-600">
              AI-generated quizzes with difficulty classification to test your knowledge.
            </p>
          </div>

          <div className="bg-white p-6 rounded-lg shadow-md">
            <div className="text-4xl mb-4">📄</div>
            <h3 className="text-xl font-semibold mb-2">Text Summarization</h3>
            <p className="text-gray-600">
              Automatically summarize lecture notes and textbooks using neural networks.
            </p>
          </div>

          <div className="bg-white p-6 rounded-lg shadow-md">
            <div className="text-4xl mb-4">💪</div>
            <h3 className="text-xl font-semibold mb-2">Motivational Feedback</h3>
            <p className="text-gray-600">
              Get personalized encouragement and feedback based on your performance.
            </p>
          </div>
        </div>

        {/* CTA Section */}
        <div className="text-center mt-16">
          <p className="text-gray-600 mb-4">2-minute setup, lifetime access to personalized study guides</p>
          {!isAuthenticated && (
            <div className="space-x-4">
              <Link
                to="/register"
                className="inline-block bg-indigo-600 text-white px-6 py-2 rounded-lg font-semibold hover:bg-indigo-700 transition"
              >
                Sign Up
              </Link>
              <Link
                to="/login"
                className="inline-block bg-white text-indigo-600 px-6 py-2 rounded-lg font-semibold border-2 border-indigo-600 hover:bg-indigo-50 transition"
              >
                Login
              </Link>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default LandingPage;

