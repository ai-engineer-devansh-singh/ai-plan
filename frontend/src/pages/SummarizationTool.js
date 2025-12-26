import React, { useState } from 'react';
import { summarizationAPI } from '../services/api';

function SummarizationTool() {
  const [text, setText] = useState('');
  const [compressionLevel, setCompressionLevel] = useState(0.3);
  const [summary, setSummary] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const response = await summarizationAPI.summarize({
        text,
        compression_level: compressionLevel
      });
      setSummary(response.data);
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to summarize text');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4 max-w-4xl">
        <h1 className="text-3xl font-bold mb-8">Text Summarization</h1>

        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="bg-white p-8 rounded-lg shadow mb-8">
          <div className="mb-4">
            <label className="block text-gray-700 font-bold mb-2">
              Paste your text (100-50,000 characters)
            </label>
            <textarea
              value={text}
              onChange={(e) => setText(e.target.value)}
              required
              minLength={100}
              maxLength={50000}
              rows={10}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
              placeholder="Paste your lecture notes, textbook section, or article here..."
            />
            <p className="text-sm text-gray-500 mt-1">
              {text.length} characters
            </p>
          </div>

          <div className="mb-4">
            <label className="block text-gray-700 font-bold mb-2">
              Compression Level
            </label>
            <select
              value={compressionLevel}
              onChange={(e) => setCompressionLevel(parseFloat(e.target.value))}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
            >
              <option value={0.2}>20% (Very Short)</option>
              <option value={0.3}>30% (Short)</option>
              <option value={0.5}>50% (Medium)</option>
            </select>
          </div>

          <button
            type="submit"
            disabled={loading || text.length < 100}
            className="bg-indigo-600 text-white px-6 py-2 rounded-lg hover:bg-indigo-700 transition disabled:opacity-50"
          >
            {loading ? 'Summarizing...' : 'Summarize'}
          </button>
        </form>

        {summary && (
          <div className="bg-white p-8 rounded-lg shadow">
            <h2 className="text-2xl font-bold mb-4">Summary</h2>
            <div className="mb-4 text-gray-600">
              <p>Original: {summary.original_word_count} words</p>
              <p>Summary: {summary.summary_word_count} words</p>
              <p>Compression: {summary.compression_ratio}x</p>
            </div>
            <div className="border rounded-lg p-4 bg-gray-50">
              <p className="whitespace-pre-wrap">{summary.summary}</p>
            </div>
            <button
              onClick={() => navigator.clipboard.writeText(summary.summary)}
              className="mt-4 bg-green-600 text-white px-6 py-2 rounded-lg hover:bg-green-700 transition"
            >
              Copy Summary
            </button>
          </div>
        )}
      </div>
    </div>
  );
}

export default SummarizationTool;

