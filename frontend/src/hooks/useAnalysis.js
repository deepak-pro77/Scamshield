import { useState, useCallback } from "react";
import { analyzeMessage as analyzeAPI } from "../utils/api";

/**
 * Custom hook managing the scam analysis lifecycle:
 * loading state, results, error handling, and stats tracking.
 */
export function useAnalysis() {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [stats, setStats] = useState({ scans: 0, threats: 0 });

  const analyze = useCallback(async (message) => {
    if (!message.trim()) return;

    setLoading(true);
    setError(null);

    try {
      const data = await analyzeAPI(message);
      setResult(data);
      setStats((prev) => ({
        scans: prev.scans + 1,
        threats: data.score >= 50 ? prev.threats + 1 : prev.threats,
      }));
    } catch (err) {
      const msg =
        err.response?.data?.detail || err.message || "Analysis failed. Please try again.";
      setError(msg);
      setResult(null);
    } finally {
      setLoading(false);
    }
  }, []);

  const reset = useCallback(() => {
    setResult(null);
    setError(null);
  }, []);

  return { loading, result, error, stats, analyze, reset };
}
