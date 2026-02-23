import React from "react";
import Header from "./components/Header";
import Hero from "./components/Hero";
import MessageInput from "./components/MessageInput";
import ResultsPanel from "./components/ResultsPanel";
import Footer from "./components/Footer";
import { useAnalysis } from "./hooks/useAnalysis";

export default function App() {
  const { loading, result, error, stats, analyze } = useAnalysis();

  return (
    <>
      {/* Background grid */}
      <div className="grid-bg" />

      <div className="app-container">
        <Header stats={stats} />
        <Hero />
        <MessageInput onAnalyze={analyze} loading={loading} />

        {/* Error display */}
        {error && (
          <div style={errorStyle}>
            <span>⚠️</span>
            <span>{error}</span>
          </div>
        )}

        {/* Results */}
        <ResultsPanel result={result} />

        <Footer />
      </div>
    </>
  );
}

const errorStyle = {
  display: "flex",
  alignItems: "center",
  gap: 10,
  padding: "14px 20px",
  background: "rgba(239,68,68,0.1)",
  border: "1px solid rgba(239,68,68,0.2)",
  borderRadius: "var(--radius-md)",
  color: "var(--accent-red)",
  fontSize: 14,
  marginBottom: 20,
};
