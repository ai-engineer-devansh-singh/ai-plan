import React, { useState, useEffect } from "react";
import { useParams, useNavigate, useLocation } from "react-router-dom";
import { quizzesAPI, resourcesAPI } from "../services/api";

function QuizInterface() {
  const { quizId } = useParams();
  const navigate = useNavigate();
  const location = useLocation();
  const planId = location.state?.planId; // Get planId from navigation state
  const [quiz, setQuiz] = useState(null);
  const [answers, setAnswers] = useState({});
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [results, setResults] = useState(null);
  const [resources, setResources] = useState([]);
  const [loadingResources, setLoadingResources] = useState(false);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchQuiz();
  }, [quizId]);

  const fetchQuiz = async () => {
    try {
      const response = await quizzesAPI.getById(quizId);
      setQuiz(response.data.quiz);
    } catch (error) {
      console.error("Error fetching quiz:", error);
    } finally {
      setLoading(false);
    }
  };

  const handleAnswerSelect = (questionId, answer) => {
    setAnswers({
      ...answers,
      [questionId]: answer,
    });
  };

  const handleSubmit = async () => {
    try {
      const response = await quizzesAPI.submit(quizId, answers);
      setResults(response.data);
      
      // Fetch resource recommendations if there are weak topics or low score
      const topicName = quiz?.topic_name || response.data.weak_topics?.[0] || "";
      const subject = quiz?.course_name || topicName; // Use course name if available, fallback to topic
      
      if (response.data.weak_topics && response.data.weak_topics.length > 0) {
        fetchResources(response.data.weak_topics[0], subject);
      } else if (response.data.percentage < 70) {
        // Also fetch resources if score is below 70%
        fetchResources(topicName, subject);
      }
    } catch (error) {
      console.error("Error submitting quiz:", error);
    }
  };

  const fetchResources = async (topicName, subject) => {
    setLoadingResources(true);
    try {
      const response = await resourcesAPI.getResources({
        topic: topicName,
        subject: subject,
        limit: 6
      });
      setResources(response.data.resources || []);
    } catch (error) {
      console.error("Error fetching resources:", error);
    } finally {
      setLoadingResources(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        Loading...
      </div>
    );
  }

  if (results) {
    // Determine score color based on percentage
    const getScoreColor = (percentage) => {
      if (percentage >= 90) return "text-green-600";
      if (percentage >= 70) return "text-blue-600";
      if (percentage >= 50) return "text-yellow-600";
      return "text-red-600";
    };

    const getFeedbackBgColor = (percentage) => {
      if (percentage >= 90) return "bg-green-50 border-green-200";
      if (percentage >= 70) return "bg-blue-50 border-blue-200";
      if (percentage >= 50) return "bg-yellow-50 border-yellow-200";
      return "bg-red-50 border-red-200";
    };

    return (
      <div className="min-h-screen bg-gray-50 py-8">
        <div className="container mx-auto px-4 max-w-4xl">
          <div className="bg-white p-8 rounded-lg shadow">
            <h2 className="text-3xl font-bold mb-4">Quiz Results</h2>
            
            {/* Score Display */}
            <div className={`text-3xl font-bold mb-6 ${getScoreColor(results.percentage)}`}>
              Score: {results.score}/{results.total_questions} ({results.percentage.toFixed(1)}%)
            </div>

            {/* Enhanced Feedback Display */}
            <div className={`${getFeedbackBgColor(results.percentage)} border-2 rounded-lg p-6 mb-6`}>
              <div className="flex items-start">
                <div className="text-3xl mr-4">
                  {results.percentage >= 90 ? "🎉" : results.percentage >= 70 ? "👍" : results.percentage >= 50 ? "💪" : "📚"}
                </div>
                <div className="flex-1">
                  <h3 className="text-lg font-semibold mb-2">Feedback</h3>
                  <p className="text-lg leading-relaxed">{results.feedback}</p>
                </div>
              </div>
            </div>

            {/* Question Review */}
            <div className="mb-6">
              <h3 className="text-xl font-semibold mb-4">Question Review</h3>
              <div className="space-y-4">
                {results.answers.map((answer, index) => (
                  <div key={index} className={`border-2 rounded-lg p-4 ${
                    answer.is_correct ? "border-green-200 bg-green-50" : "border-red-200 bg-red-50"
                  }`}>
                    <p className="font-semibold mb-2">{answer.question_text}</p>
                    <p
                      className={`font-medium mb-1 ${
                        answer.is_correct ? "text-green-700" : "text-red-700"
                      }`}
                    >
                      Your answer: {answer.user_answer}{" "}
                      {answer.is_correct ? "✓ Correct" : "✗ Incorrect"}
                    </p>
                    {!answer.is_correct && (
                      <p className="text-gray-700 font-medium mb-2">
                        Correct answer: {answer.correct_answer}
                      </p>
                    )}
                    {answer.explanation && (
                      <p className="text-gray-600 mt-2 italic">{answer.explanation}</p>
                    )}
                  </div>
                ))}
              </div>
            </div>

            {/* Resource Recommendations */}
            {(results.weak_topics?.length > 0 || results.percentage < 70) && (
              <div className="mb-6">
                <h3 className="text-xl font-semibold mb-4">
                  📚 Recommended Study Resources
                </h3>
                {loadingResources ? (
                  <div className="text-center py-4 text-gray-600">
                    Loading resources...
                  </div>
                ) : resources.length > 0 ? (
                  <div className="grid md:grid-cols-2 gap-4">
                    {resources.map((resource, index) => (
                      <div
                        key={resource._id || index}
                        className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition bg-white"
                      >
                        <div className="flex items-start justify-between mb-2">
                          <h4 className="font-semibold text-lg flex-1">
                            {resource.title}
                          </h4>
                          {resource.resource_type && (
                            <span className="ml-2 px-2 py-1 bg-indigo-100 text-indigo-700 rounded text-xs">
                              {resource.resource_type}
                            </span>
                          )}
                        </div>
                        {resource.description && (
                          <p className="text-gray-600 text-sm mb-3">
                            {resource.description}
                          </p>
                        )}
                        <div className="flex items-center justify-between">
                          <div className="flex items-center space-x-2 text-sm text-gray-500">
                            {resource.estimated_time_minutes && (
                              <span>⏱ {resource.estimated_time_minutes} min</span>
                            )}
                            {resource.difficulty_level && (
                              <span>• {resource.difficulty_level}</span>
                            )}
                            {resource.is_free && (
                              <span className="text-green-600">• Free</span>
                            )}
                          </div>
                          <a
                            href={resource.url}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="text-indigo-600 hover:text-indigo-800 font-medium text-sm"
                          >
                            Visit Resource →
                          </a>
                        </div>
                      </div>
                    ))}
                  </div>
                ) : (
                  <div className="text-center py-4 text-gray-600">
                    No resources found. Try searching for study materials on your own.
                  </div>
                )}
              </div>
            )}

            <div className="mt-6 flex space-x-4">
              {planId && (
                <button
                  onClick={() => navigate(`/study-plan/${planId}`)}
                  className="bg-indigo-600 text-white px-6 py-2 rounded-lg hover:bg-indigo-700 transition"
                >
                  Back to Study Plan
                </button>
              )}
              <button
                onClick={() => navigate("/dashboard")}
                className="bg-indigo-600 text-white px-6 py-2 rounded-lg hover:bg-indigo-700 transition"
              >
                Back to Dashboard
              </button>
              <button
                onClick={() => navigate("/dashboard")}
                className="bg-green-600 text-white px-6 py-2 rounded-lg hover:bg-green-700 transition"
              >
                View Progress
              </button>
            </div>
          </div>
        </div>
      </div>
    );
  }

  if (!quiz) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        Quiz not found
      </div>
    );
  }

  const question = quiz.questions[currentQuestion];

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4 max-w-4xl">
        <div className="bg-white p-8 rounded-lg shadow">
          <div className="mb-4">
            <h2 className="text-2xl font-bold">{quiz.topic_name}</h2>
            <p className="text-gray-600">
              Question {currentQuestion + 1} of {quiz.questions.length}
            </p>
            <div className="w-full bg-gray-200 rounded-full h-2 mt-2">
              <div
                className="bg-indigo-600 h-2 rounded-full"
                style={{
                  width: `${
                    ((currentQuestion + 1) / quiz.questions.length) * 100
                  }%`,
                }}
              ></div>
            </div>
          </div>

          <div className="mb-6">
            <h3 className="text-xl font-semibold mb-4">
              {question.question_text}
            </h3>
            <div className="space-y-2">
              {question.options.map((option) => (
                <label
                  key={option.label}
                  className={`block p-4 border rounded-lg cursor-pointer ${
                    answers[question.question_id] === option.label
                      ? "border-indigo-600 bg-indigo-50"
                      : "border-gray-300 hover:border-indigo-300"
                  }`}
                >
                  <input
                    type="radio"
                    name={`question-${question.question_id}`}
                    value={option.label}
                    checked={answers[question.question_id] === option.label}
                    onChange={() =>
                      handleAnswerSelect(question.question_id, option.label)
                    }
                    className="mr-2"
                  />
                  <span>
                    {option.label}: {option.text}
                  </span>
                </label>
              ))}
            </div>
          </div>

          <div className="flex justify-between">
            <button
              onClick={() =>
                setCurrentQuestion(Math.max(0, currentQuestion - 1))
              }
              disabled={currentQuestion === 0}
              className="bg-gray-600 text-white px-6 py-2 rounded-lg hover:bg-gray-700 transition disabled:opacity-50"
            >
              Previous
            </button>
            {currentQuestion < quiz.questions.length - 1 ? (
              <button
                onClick={() => setCurrentQuestion(currentQuestion + 1)}
                className="bg-indigo-600 text-white px-6 py-2 rounded-lg hover:bg-indigo-700 transition"
              >
                Next
              </button>
            ) : (
              <button
                onClick={handleSubmit}
                disabled={Object.keys(answers).length < quiz.questions.length}
                className="bg-green-600 text-white px-6 py-2 rounded-lg hover:bg-green-700 transition disabled:opacity-50"
              >
                Submit Quiz
              </button>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

export default QuizInterface;
