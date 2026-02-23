/**
 * ScamShield API Service
 *
 * Handles all communication between the React frontend
 * and the FastAPI backend.
 */

const API_BASE = "/api";

/**
 * Analyze a message for scam indicators.
 * @param {string} message - The suspicious text to analyze.
 * @returns {Promise<Object>} Analysis result from the backend.
 */
export async function analyzeMessage(message) {
  const response = await fetch(`${API_BASE}/analyze`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message }),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(error.detail || `Analysis failed (${response.status})`);
  }

  return response.json();
}

/**
 * Fetch example scam messages for testing.
 * @returns {Promise<Array>} List of example messages.
 */
export async function fetchExamples() {
  const response = await fetch(`${API_BASE}/examples`);
  if (!response.ok) throw new Error("Failed to load examples");
  return response.json();
}

/**
 * Fetch application statistics.
 * @returns {Promise<Object>} Stats object with scan counts.
 */
export async function fetchStats() {
  const response = await fetch(`${API_BASE}/stats`);
  if (!response.ok) throw new Error("Failed to load stats");
  return response.json();
}

/**
 * Check backend health.
 * @returns {Promise<Object>} Health status.
 */
export async function checkHealth() {
  const response = await fetch(`${API_BASE}/health`);
  if (!response.ok) throw new Error("Backend unavailable");
  return response.json();
}
