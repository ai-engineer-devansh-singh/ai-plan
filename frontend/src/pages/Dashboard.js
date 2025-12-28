import React, { useState, useEffect } from "react";
import { Link, useNavigate, useLocation } from "react-router-dom";
import { useAuth } from "../contexts/AuthContext";
import { dashboardAPI } from "../services/api";

function Dashboard() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();
  const [dashboardData, setDashboardData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    fetchDashboard();
  }, [location.pathname]); // Refresh when navigating to dashboard

  const fetchDashboard = async () => {
    try {
      setError("");
      console.log("Fetching dashboard data...");
      const token = localStorage.getItem("token");
      console.log("Token exists:", !!token);

      const response = await dashboardAPI.getDashboard();
      console.log("Dashboard API response:", response);
      setDashboardData(response.data);
      console.log("Dashboard data loaded:", response.data);

      // Log if no plans found
      if (
        !response.data.active_plans ||
        response.data.active_plans.length === 0
      ) {
        console.warn("No active plans found for user");
      }
    } catch (error) {
      console.error("Error fetching dashboard:", error);
      console.error("Error response:", error.response);
      const errorMessage =
        error.response?.data?.error ||
        error.message ||
        "Failed to load dashboard";
      setError(errorMessage);

      // If it's a 401, user might not be authenticated
      if (error.response?.status === 401) {
        setError("Please login again. Redirecting...");
        setTimeout(() => {
          logout();
        }, 2000);
      } else if (
        error.code === "ECONNREFUSED" ||
        error.message.includes("Network Error")
      ) {
        setError(
          "Cannot connect to backend server. Please make sure the backend is running on http://localhost:5000"
        );
      }
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow">
        <div className="container mx-auto px-4 py-4 flex justify-between items-center">
          <h1 className="text-2xl font-bold text-gray-900">AI Study Pal</h1>
          <div className="flex items-center space-x-4">
            <span className="text-gray-700">
              Welcome, {user?.full_name || user?.email}
            </span>
            <button
              onClick={logout}
              className="bg-red-600 text-white px-4 py-2 rounded-lg hover:bg-red-700 transition"
            >
              Logout
            </button>
          </div>
        </div>
      </header>

      <div className="container mx-auto px-4 py-8">
        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
            <p className="font-bold">Error loading dashboard:</p>
            <p>{error}</p>
            <button
              onClick={fetchDashboard}
              className="mt-2 bg-red-600 text-white px-4 py-2 rounded hover:bg-red-700 transition text-sm"
            >
              Retry
            </button>
          </div>
        )}

        {/* Quick Stats */}
        <div className="grid md:grid-cols-4 gap-6 mb-8">
          <div className="bg-white p-6 rounded-lg shadow">
            <h3 className="text-gray-600 text-sm mb-2">Active Plans</h3>
            <p className="text-3xl font-bold text-indigo-600">
              {dashboardData?.stats?.active_plans || 0}
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow">
            <h3 className="text-gray-600 text-sm mb-2">Quizzes Taken</h3>
            <p className="text-3xl font-bold text-indigo-600">
              {dashboardData?.stats?.total_quizzes_taken || 0}
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow">
            <h3 className="text-gray-600 text-sm mb-2">Average Score</h3>
            <p className="text-3xl font-bold text-indigo-600">
              {dashboardData?.stats?.average_quiz_score || 0}%
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow">
            <h3 className="text-gray-600 text-sm mb-2">Study Hours</h3>
            <p className="text-3xl font-bold text-indigo-600">
              {dashboardData?.stats?.total_study_hours || 0}
            </p>
          </div>
        </div>

        {/* Actions */}
        <div className="grid md:grid-cols-3 gap-6 mb-8">
          <Link
            to="/study-plan"
            className="bg-indigo-600 text-white p-6 rounded-lg shadow hover:bg-indigo-700 transition text-center"
          >
            <div className="text-4xl mb-2">📚</div>
            <h3 className="text-xl font-semibold">Create Study Plan</h3>
          </Link>
          <Link
            to="/summarize"
            className="bg-green-600 text-white p-6 rounded-lg shadow hover:bg-green-700 transition text-center"
          >
            <div className="text-4xl mb-2">📄</div>
            <h3 className="text-xl font-semibold">Summarize Text</h3>
          </Link>
          {dashboardData?.active_plans?.length > 0 ? (
            <Link
              to={`/study-plan/${dashboardData.active_plans[0]._id}`}
              className="bg-purple-600 text-white p-6 rounded-lg shadow hover:bg-purple-700 transition text-center"
            >
              <div className="text-4xl mb-2">📝</div>
              <h3 className="text-xl font-semibold">Take Quiz</h3>
              <p className="text-sm mt-2">From your study plan</p>
            </Link>
          ) : (
            <div className="bg-purple-600 text-white p-6 rounded-lg shadow text-center opacity-75">
              <div className="text-4xl mb-2">📝</div>
              <h3 className="text-xl font-semibold">Take Quiz</h3>
              <p className="text-sm mt-2">Create a study plan first</p>
            </div>
          )}
        </div>

        {/* Active Plans */}
        <div className="bg-white rounded-lg shadow p-6 mb-8">
          <h2 className="text-2xl font-bold mb-4">Active Study Plans</h2>
          {!dashboardData ? (
            <p className="text-gray-600">Loading study plans...</p>
          ) : dashboardData?.active_plans?.length > 0 ? (
            <div className="space-y-4">
              {dashboardData.active_plans.map((plan) => (
                <div
                  key={plan._id}
                  className="border rounded-lg p-4 hover:shadow-md transition cursor-pointer"
                  onClick={() => navigate(`/study-plan/${plan._id}`)}
                >
                  <div className="flex justify-between items-start">
                    <div className="flex-1">
                      <h3 className="text-xl font-semibold">
                        {plan.course_name}
                      </h3>
                      <p className="text-gray-600">
                        Exam Date:{" "}
                        {new Date(plan.exam_date).toLocaleDateString()}
                      </p>
                      <p className="text-gray-600">
                        Progress: {plan.completion_percentage}%
                      </p>
                      <div className="w-full bg-gray-200 rounded-full h-2 mt-2">
                        <div
                          className="bg-indigo-600 h-2 rounded-full transition-all"
                          style={{ width: `${plan.completion_percentage}%` }}
                        ></div>
                      </div>
                    </div>
                    <button
                      onClick={(e) => {
                        e.stopPropagation();
                        navigate(`/study-plan/${plan._id}`);
                      }}
                      className="ml-4 bg-indigo-600 text-white px-4 py-2 rounded-lg hover:bg-indigo-700 transition text-sm"
                    >
                      View Details
                    </button>
                  </div>
                </div>
              ))}
            </div>
          ) : dashboardData ? (
            <div>
              <p className="text-gray-600 mb-4">
                No active study plans. Create one to get started!
              </p>
              <Link
                to="/study-plan"
                className="inline-block bg-indigo-600 text-white px-6 py-2 rounded-lg hover:bg-indigo-700 transition"
              >
                Create Study Plan
              </Link>
            </div>
          ) : (
            <p className="text-gray-600">Loading...</p>
          )}
        </div>

        {/* Recent Quiz Attempts */}
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-2xl font-bold mb-4">Recent Quiz Attempts</h2>
          {dashboardData?.recent_quiz_attempts?.length > 0 ? (
            <div className="space-y-4">
              {dashboardData.recent_quiz_attempts.map((attempt) => {
                const getScoreColor = (percentage) => {
                  if (percentage >= 90) return "text-green-600";
                  if (percentage >= 70) return "text-blue-600";
                  if (percentage >= 50) return "text-yellow-600";
                  return "text-red-600";
                };

                const getScoreBgColor = (percentage) => {
                  if (percentage >= 90) return "bg-green-50 border-green-200";
                  if (percentage >= 70) return "bg-blue-50 border-blue-200";
                  if (percentage >= 50) return "bg-yellow-50 border-yellow-200";
                  return "bg-red-50 border-red-200";
                };

                return (
                  <div
                    key={attempt._id}
                    className={`border-2 rounded-lg p-4 ${getScoreBgColor(attempt.percentage)}`}
                  >
                    <div className="flex justify-between items-start mb-2">
                      <div>
                        <h3 className="text-xl font-semibold">
                          {attempt.topic_name}
                        </h3>
                        <p className={`text-lg font-bold ${getScoreColor(attempt.percentage)}`}>
                          Score: {attempt.score}/{attempt.total_questions} (
                          {attempt.percentage?.toFixed(1) || attempt.percentage}%)
                        </p>
                      </div>
                      <p className="text-sm text-gray-500">
                        {new Date(attempt.completed_at).toLocaleDateString()}
                      </p>
                    </div>
                    {attempt.feedback && (
                      <div className="mt-3 pt-3 border-t border-gray-300">
                        <p className="text-sm font-medium text-gray-700 mb-1">
                          💬 Feedback:
                        </p>
                        <p className="text-gray-600 italic">{attempt.feedback}</p>
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          ) : (
            <p className="text-gray-600">
              No quiz attempts yet. Take a quiz to see your progress!
            </p>
          )}
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
