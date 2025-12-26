import React, { useState, useEffect } from "react";
import { useParams, useNavigate, useLocation } from "react-router-dom";
import { quizzesAPI } from "../services/api";

function QuizInterface() {
  const { quizId } = useParams();
  const navigate = useNavigate();
  const location = useLocation();
  const planId = location.state?.planId; // Get planId from navigation state
  const [quiz, setQuiz] = useState(null);
  const [answers, setAnswers] = useState({});
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [results, setResults] = useState(null);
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
    } catch (error) {
      console.error("Error submitting quiz:", error);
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
    return (
      <div className="min-h-screen bg-gray-50 py-8">
        <div className="container mx-auto px-4 max-w-4xl">
          <div className="bg-white p-8 rounded-lg shadow">
            <h2 className="text-3xl font-bold mb-4">Quiz Results</h2>
            <div className="text-2xl mb-4">
              Score: {results.score}/{results.total_questions} (
              {results.percentage}%)
            </div>
            <p className="text-lg mb-6">{results.feedback}</p>

            <div className="space-y-4">
              {results.answers.map((answer, index) => (
                <div key={index} className="border rounded-lg p-4">
                  <p className="font-semibold mb-2">{answer.question_text}</p>
                  <p
                    className={
                      answer.is_correct ? "text-green-600" : "text-red-600"
                    }
                  >
                    Your answer: {answer.user_answer}{" "}
                    {answer.is_correct ? "✓" : "✗"}
                  </p>
                  {!answer.is_correct && (
                    <p className="text-gray-600">
                      Correct answer: {answer.correct_answer}
                    </p>
                  )}
                  <p className="text-gray-600 mt-2">{answer.explanation}</p>
                </div>
              ))}
            </div>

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
