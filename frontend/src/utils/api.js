import axios from "axios";

const API_BASE = "/api/v1";

const client = axios.create({
  baseURL: API_BASE,
  headers: { "Content-Type": "application/json" },
  timeout: 15000,
});

/**
 * Analyze a message for scam indicators.
 * @param {string} message - The message text to analyze
 * @returns {Promise<object>} Analysis result
 */
export async function analyzeMessage(message) {
  const { data } = await client.post("/analyze", { message });
  return data;
}

/**
 * Fetch example messages for testing.
 * @returns {Promise<Array>} List of example messages
 */
export async function fetchExamples() {
  const { data } = await client.get("/examples");
  return data;
}

/**
 * Fetch analysis statistics.
 * @returns {Promise<object>} Stats object
 */
export async function fetchStats() {
  const { data } = await client.get("/stats");
  return data;
}

/**
 * Health check.
 * @returns {Promise<object>} Health status
 */
export async function healthCheck() {
  const { data } = await client.get("/health");
  return data;
}
