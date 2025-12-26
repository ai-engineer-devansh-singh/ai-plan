import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { studyPlansAPI } from "../services/api";

function StudyPlanGenerator() {
  const [step, setStep] = useState(1);
  const [formData, setFormData] = useState({
    course_name: "",
    exam_date: "",
    available_hours_per_week: 8,
    difficulty_level: "Standard",
  });
  const [plan, setPlan] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError("");

    // Validate all required fields
    if (!formData.course_name.trim()) {
      setError("Course name is required");
      setLoading(false);
      return;
    }
    if (!formData.exam_date) {
      setError("Exam date is required");
      setLoading(false);
      return;
    }
    if (
      !formData.available_hours_per_week ||
      formData.available_hours_per_week < 1
    ) {
      setError("Available hours per week is required");
      setLoading(false);
      return;
    }

    try {
      const response = await studyPlansAPI.create(formData);
      const planId = response.data.plan._id;
      // Navigate to study plan detail page
      navigate(`/study-plan/${planId}`);
    } catch (err) {
      setError(err.response?.data?.error || "Failed to create study plan");
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4 max-w-4xl">
        <h1 className="text-3xl font-bold mb-8">Create Study Plan</h1>

        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
            {error}
          </div>
        )}

        {!plan ? (
          <form
            onSubmit={handleSubmit}
            className="bg-white p-8 rounded-lg shadow"
            noValidate
          >
            {/* Step 1: Course Selection */}
            {step === 1 && (
              <div>
                <h2 className="text-2xl font-semibold mb-4">
                  Step 1: Course Selection
                </h2>
                <div className="mb-4">
                  <label className="block text-gray-700 font-bold mb-2">
                    Course Name *
                  </label>
                  <input
                    type="text"
                    name="course_name"
                    value={formData.course_name}
                    onChange={handleChange}
                    required
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
                    placeholder="e.g., Calculus I, Chemistry I"
                  />
                </div>
                <button
                  type="button"
                  onClick={(e) => {
                    e.preventDefault();
                    e.stopPropagation();
                    if (!formData.course_name.trim()) {
                      setError("Course name is required");
                      return;
                    }
                    setError("");
                    setStep(2);
                  }}
                  className="bg-indigo-600 text-white px-6 py-2 rounded-lg hover:bg-indigo-700 transition cursor-pointer"
                >
                  Next
                </button>
              </div>
            )}

            {/* Step 2: Exam Details */}
            {step === 2 && (
              <div>
                <h2 className="text-2xl font-semibold mb-4">
                  Step 2: Exam Details
                </h2>
                <div className="mb-4">
                  <label className="block text-gray-700 font-bold mb-2">
                    Exam Date *
                  </label>
                  <input
                    type="date"
                    name="exam_date"
                    value={formData.exam_date}
                    onChange={handleChange}
                    required
                    min={new Date().toISOString().split("T")[0]}
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
                  />
                </div>
                <div className="mb-4">
                  <label className="block text-gray-700 font-bold mb-2">
                    Available Hours per Week *
                  </label>
                  <input
                    type="number"
                    name="available_hours_per_week"
                    value={formData.available_hours_per_week}
                    onChange={handleChange}
                    required
                    min="1"
                    max="20"
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
                  />
                </div>
                <div className="flex space-x-4">
                  <button
                    type="button"
                    onClick={(e) => {
                      e.preventDefault();
                      e.stopPropagation();
                      setStep(1);
                    }}
                    className="bg-gray-600 text-white px-6 py-2 rounded-lg hover:bg-gray-700 transition cursor-pointer"
                  >
                    Back
                  </button>
                  <button
                    type="button"
                    onClick={(e) => {
                      e.preventDefault();
                      e.stopPropagation();
                      if (!formData.exam_date) {
                        setError("Exam date is required");
                        return;
                      }
                      if (
                        !formData.available_hours_per_week ||
                        formData.available_hours_per_week < 1
                      ) {
                        setError("Available hours per week is required");
                        return;
                      }
                      setError("");
                      setStep(3);
                    }}
                    className="bg-indigo-600 text-white px-6 py-2 rounded-lg hover:bg-indigo-700 transition cursor-pointer"
                  >
                    Next
                  </button>
                </div>
              </div>
            )}

            {/* Step 3: Difficulty Level */}
            {step === 3 && (
              <div>
                <h2 className="text-2xl font-semibold mb-4">
                  Step 3: Difficulty Level
                </h2>
                <div className="mb-4">
                  <label className="block text-gray-700 font-bold mb-2">
                    Select Difficulty Level
                  </label>
                  <div className="space-y-2">
                    {["Foundational", "Standard", "Advanced"].map((level) => (
                      <label key={level} className="flex items-center">
                        <input
                          type="radio"
                          name="difficulty_level"
                          value={level}
                          checked={formData.difficulty_level === level}
                          onChange={handleChange}
                          className="mr-2"
                        />
                        <span>{level}</span>
                      </label>
                    ))}
                  </div>
                </div>
                <div className="flex space-x-4">
                  <button
                    type="button"
                    onClick={(e) => {
                      e.preventDefault();
                      e.stopPropagation();
                      setStep(2);
                    }}
                    className="bg-gray-600 text-white px-6 py-2 rounded-lg hover:bg-gray-700 transition cursor-pointer"
                  >
                    Back
                  </button>
                  <button
                    type="submit"
                    disabled={loading}
                    className="bg-indigo-600 text-white px-6 py-2 rounded-lg hover:bg-indigo-700 transition disabled:opacity-50"
                  >
                    {loading ? "Generating..." : "Generate Plan"}
                  </button>
                </div>
              </div>
            )}
          </form>
        ) : (
          <div className="bg-white p-8 rounded-lg shadow">
            <h2 className="text-2xl font-semibold mb-4">Your Study Plan</h2>
            <div className="mb-4">
              <h3 className="text-xl font-semibold">{plan.course_name}</h3>
              <p className="text-gray-600">
                Exam Date: {new Date(plan.exam_date).toLocaleDateString()}
              </p>
            </div>

            <div className="space-y-4">
              {plan.topics.map((topic, index) => (
                <div key={topic.topic_id} className="border rounded-lg p-4">
                  <h4 className="text-lg font-semibold">
                    Week {topic.week}: {topic.topic_name}
                  </h4>
                  <p className="text-gray-600">
                    Hours: {topic.hours_allocated}
                  </p>
                  <div className="mt-2">
                    <p className="font-semibold">Study Tips:</p>
                    <ul className="list-disc list-inside text-gray-600">
                      {topic.study_tips.map((tip, i) => (
                        <li key={i}>{tip}</li>
                      ))}
                    </ul>
                  </div>
                </div>
              ))}
            </div>

            <div className="mt-6 flex space-x-4">
              <button
                onClick={() => navigate("/dashboard")}
                className="bg-indigo-600 text-white px-6 py-2 rounded-lg hover:bg-indigo-700 transition"
              >
                Save Plan
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default StudyPlanGenerator;
