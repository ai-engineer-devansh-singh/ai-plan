import React, { useState, useEffect } from "react";
import { useParams, useNavigate, useLocation } from "react-router-dom";
import { studyPlansAPI, quizzesAPI, resourcesAPI } from "../services/api";

function StudyPlanDetail() {
  const { planId } = useParams();
  const navigate = useNavigate();
  const location = useLocation();
  const [plan, setPlan] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [generatingQuiz, setGeneratingQuiz] = useState(null);
  const [topicResources, setTopicResources] = useState({});
  const [loadingResources, setLoadingResources] = useState({});

  useEffect(() => {
    fetchPlan();
  }, [planId]); // Refresh when planId changes

  // Refresh when navigating back to this page
  useEffect(() => {
    // Refresh when component becomes visible
    const handleVisibilityChange = () => {
      if (
        !document.hidden &&
        window.location.pathname.includes(`/study-plan/${planId}`)
      ) {
        fetchPlan();
      }
    };

    const handleFocus = () => {
      if (window.location.pathname.includes(`/study-plan/${planId}`)) {
        fetchPlan();
      }
    };

    // Handle browser back/forward navigation
    const handlePopState = () => {
      if (window.location.pathname.includes(`/study-plan/${planId}`)) {
        setTimeout(fetchPlan, 100);
      }
    };

    document.addEventListener("visibilitychange", handleVisibilityChange);
    window.addEventListener("focus", handleFocus);
    window.addEventListener("popstate", handlePopState);

    return () => {
      document.removeEventListener("visibilitychange", handleVisibilityChange);
      window.removeEventListener("focus", handleFocus);
      window.removeEventListener("popstate", handlePopState);
    };
  }, [planId]);

  const fetchPlan = async () => {
    try {
      const response = await studyPlansAPI.getById(planId);
      setPlan(response.data.plan);
    } catch (err) {
      setError(err.response?.data?.error || "Failed to load study plan");
    } finally {
      setLoading(false);
    }
  };

  const handleTakeQuiz = async (topic) => {
    setGeneratingQuiz(topic.topic_id);
    setError("");

    try {
      const response = await quizzesAPI.create({
        course_name: plan.course_name,
        topic_name: topic.topic_name,
        difficulty: plan.difficulty_level,
        num_questions: 8,
      });

      // Navigate to quiz page with planId in state for navigation back
      navigate(`/quiz/${response.data.quiz._id}`, {
        state: { planId: planId, topicName: topic.topic_name },
      });
    } catch (err) {
      setError(
        err.response?.data?.error ||
          "Failed to generate quiz. Please try again."
      );
      setGeneratingQuiz(null);
    }
  };

  const handleMarkComplete = async (topicId, status) => {
    try {
      await studyPlansAPI.updateTopicStatus(planId, topicId, status);
      // Refresh plan data
      fetchPlan();
    } catch (err) {
      setError(err.response?.data?.error || "Failed to update topic status");
    }
  };

  const fetchResourcesForTopic = async (topicName) => {
    if (topicResources[topicName]) {
      return; // Already loaded
    }

    setLoadingResources(prev => ({ ...prev, [topicName]: true }));
    try {
      const response = await resourcesAPI.getResources({
        topic: topicName,
        subject: plan?.course_name || "",
        difficulty_level: plan?.difficulty_level || "Standard",
        limit: 4
      });
      setTopicResources(prev => ({
        ...prev,
        [topicName]: response.data.resources || []
      }));
    } catch (error) {
      console.error("Error fetching resources:", error);
      setTopicResources(prev => ({
        ...prev,
        [topicName]: []
      }));
    } finally {
      setLoadingResources(prev => ({ ...prev, [topicName]: false }));
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading study plan...</div>
      </div>
    );
  }

  if (error && !plan) {
    return (
      <div className="min-h-screen bg-gray-50 py-8">
        <div className="container mx-auto px-4 max-w-4xl">
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
            {error}
          </div>
          <button
            onClick={() => navigate("/dashboard")}
            className="mt-4 bg-indigo-600 text-white px-6 py-2 rounded-lg hover:bg-indigo-700 transition"
          >
            Back to Dashboard
          </button>
        </div>
      </div>
    );
  }

  if (!plan) {
    return null;
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4 max-w-4xl">
        <div className="mb-6">
          <button
            onClick={() => navigate("/dashboard")}
            className="text-indigo-600 hover:text-indigo-800 mb-4"
          >
            ← Back to Dashboard
          </button>
          <h1 className="text-3xl font-bold">{plan.course_name}</h1>
          <p className="text-gray-600 mt-2">
            Exam Date: {new Date(plan.exam_date).toLocaleDateString()}
          </p>
          <p className="text-gray-600">
            Progress: {plan.completion_percentage}%
          </p>
          <div className="w-full bg-gray-200 rounded-full h-3 mt-2">
            <div
              className="bg-indigo-600 h-3 rounded-full transition-all"
              style={{ width: `${plan.completion_percentage}%` }}
            ></div>
          </div>
        </div>

        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
            {error}
          </div>
        )}

        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-2xl font-bold mb-6">Study Topics</h2>
          <div className="space-y-4">
            {plan.topics.map((topic, index) => (
              <div
                key={topic.topic_id}
                className="border rounded-lg p-4 hover:shadow-md transition"
              >
                <div className="flex justify-between items-start mb-2">
                  <div className="flex-1">
                    <h3 className="text-lg font-semibold">
                      Week {topic.week}: {topic.topic_name}
                    </h3>
                    <p className="text-gray-600 text-sm">
                      Hours: {topic.hours_allocated} | Status:{" "}
                      <span
                        className={`font-semibold ${
                          topic.status === "completed"
                            ? "text-green-600"
                            : topic.status === "in_progress"
                            ? "text-yellow-600"
                            : "text-gray-500"
                        }`}
                      >
                        {topic.status.replace("_", " ").toUpperCase()}
                      </span>
                    </p>
                  </div>
                  <div className="flex space-x-2">
                    <button
                      onClick={() => handleTakeQuiz(topic)}
                      disabled={generatingQuiz === topic.topic_id}
                      className="bg-indigo-600 text-white px-4 py-2 rounded-lg hover:bg-indigo-700 transition disabled:opacity-50 text-sm"
                    >
                      {generatingQuiz === topic.topic_id
                        ? "Generating..."
                        : "Take Quiz"}
                    </button>
                  </div>
                </div>

                <div className="mt-3">
                  <p className="font-semibold text-sm mb-1">Study Tips:</p>
                  <ul className="list-disc list-inside text-gray-600 text-sm space-y-1">
                    {topic.study_tips.map((tip, i) => (
                      <li key={i}>{tip}</li>
                    ))}
                  </ul>
                </div>

                <div className="mt-3">
                  <p className="font-semibold text-sm mb-1">Key Concepts:</p>
                  <div className="flex flex-wrap gap-2">
                    {topic.key_concepts.map((concept, i) => (
                      <span
                        key={i}
                        className="bg-gray-100 text-gray-700 px-2 py-1 rounded text-sm"
                      >
                        {concept}
                      </span>
                    ))}
                  </div>
                </div>

                {/* Resource Recommendations */}
                <div className="mt-4">
                  <div className="flex items-center justify-between mb-2">
                    <p className="font-semibold text-sm">Study Resources:</p>
                    <button
                      onClick={() => fetchResourcesForTopic(topic.topic_name)}
                      className="text-xs text-indigo-600 hover:text-indigo-800"
                    >
                      {loadingResources[topic.topic_name] 
                        ? "Loading..." 
                        : topicResources[topic.topic_name] 
                        ? "Refresh" 
                        : "Load Resources"}
                    </button>
                  </div>
                  {loadingResources[topic.topic_name] ? (
                    <div className="text-sm text-gray-500 py-2">
                      Loading resources...
                    </div>
                  ) : topicResources[topic.topic_name]?.length > 0 ? (
                    <div className="space-y-2">
                      {topicResources[topic.topic_name].slice(0, 3).map((resource, idx) => (
                        <div
                          key={resource._id || idx}
                          className="bg-gray-50 border border-gray-200 rounded p-3 text-sm"
                        >
                          <div className="flex items-start justify-between">
                            <div className="flex-1">
                              <a
                                href={resource.url}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="font-medium text-indigo-600 hover:text-indigo-800"
                              >
                                {resource.title}
                              </a>
                              {resource.description && (
                                <p className="text-gray-600 text-xs mt-1 line-clamp-2">
                                  {resource.description}
                                </p>
                              )}
                            </div>
                          </div>
                          <div className="flex items-center space-x-2 mt-2 text-xs text-gray-500">
                            {resource.resource_type && (
                              <span>{resource.resource_type}</span>
                            )}
                            {resource.estimated_time_minutes && (
                              <span>• {resource.estimated_time_minutes} min</span>
                            )}
                            {resource.is_free && (
                              <span className="text-green-600">• Free</span>
                            )}
                          </div>
                        </div>
                      ))}
                    </div>
                  ) : topicResources[topic.topic_name]?.length === 0 ? (
                    <div className="text-sm text-gray-500 py-2">
                      No resources available for this topic.
                    </div>
                  ) : (
                    <div className="text-sm text-gray-500 py-2">
                      Click "Load Resources" to see recommended study materials.
                    </div>
                  )}
                </div>

                <div className="mt-4 flex space-x-2">
                  <button
                    onClick={() =>
                      handleMarkComplete(
                        topic.topic_id,
                        topic.status === "not_started"
                          ? "in_progress"
                          : topic.status === "in_progress"
                          ? "completed"
                          : "not_started"
                      )
                    }
                    className={`text-sm px-3 py-1 rounded ${
                      topic.status === "completed"
                        ? "bg-green-100 text-green-700 hover:bg-green-200"
                        : topic.status === "in_progress"
                        ? "bg-yellow-100 text-yellow-700 hover:bg-yellow-200"
                        : "bg-gray-100 text-gray-700 hover:bg-gray-200"
                    }`}
                  >
                    {topic.status === "not_started"
                      ? "Mark as In Progress"
                      : topic.status === "in_progress"
                      ? "Mark as Completed"
                      : "Mark as Not Started"}
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

export default StudyPlanDetail;
