import React, { useState, useEffect } from "react";
import { fetchExamples } from "../utils/api";

const FALLBACK_EXAMPLES = [
  { key: "phishing", label: "Phishing Email", icon: "📧", message: "" },
  { key: "lottery", label: "Lottery Scam", icon: "🎰", message: "" },
  { key: "job", label: "Fake Job", icon: "💼", message: "" },
  { key: "payment", label: "Payment Fraud", icon: "💳", message: "" },
  { key: "safe", label: "Safe Message", icon: "✅", message: "" },
];

export default function MessageInput({ onAnalyze, loading }) {
  const [message, setMessage] = useState("");
  const [examples, setExamples] = useState(FALLBACK_EXAMPLES);

  useEffect(() => {
    fetchExamples()
      .then(setExamples)
      .catch(() => {}); // fallback already set
  }, []);

  const handleAnalyze = () => {
    if (message.trim() && !loading) {
      onAnalyze(message);
    }
  };

  const handleKeyDown = (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      handleAnalyze();
    }
  };

  const loadExample = (ex) => {
    if (ex.message) {
      setMessage(ex.message);
    }
  };

  return (
    <section style={{ marginBottom: 32 }}>
      <div style={cardStyle}>
        {/* Top bar glow */}
        <div
          style={{
            position: "absolute",
            top: 0, left: 0, right: 0, height: 2,
            background: "var(--gradient-shield)",
            opacity: message ? 1 : 0,
            transition: "opacity 0.3s",
          }}
        />

        {/* Header row */}
        <div style={headerRow}>
          <div style={labelStyle}>
            <span style={dotStyle} />
            Message Scanner
          </div>
          <div style={charCountStyle}>{message.length} characters</div>
        </div>

        {/* Textarea */}
        <textarea
          style={textareaStyle}
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder={
            "Paste a suspicious message here...\n\n" +
            "Examples: phishing emails, WhatsApp scams, fake job offers, " +
            "payment fraud texts, lottery notifications..."
          }
          rows={7}
        />

        {/* Actions row */}
        <div style={actionsRow}>
          <div style={chipsContainer}>
            {examples.map((ex) => (
              <button
                key={ex.key}
                style={chipStyle}
                onClick={() => loadExample(ex)}
                onMouseEnter={(e) => {
                  e.target.style.borderColor = "var(--accent-blue)";
                  e.target.style.color = "var(--accent-blue)";
                }}
                onMouseLeave={(e) => {
                  e.target.style.borderColor = "var(--border)";
                  e.target.style.color = "var(--text-muted)";
                }}
              >
                {ex.icon} {ex.label}
              </button>
            ))}
          </div>
          <button
            style={{
              ...analyzeBtn,
              opacity: !message.trim() || loading ? 0.5 : 1,
              cursor: !message.trim() || loading ? "not-allowed" : "pointer",
            }}
            onClick={handleAnalyze}
            disabled={!message.trim() || loading}
          >
            {loading ? (
              <span style={spinnerStyle} />
            ) : (
              <span>🔍 Analyze</span>
            )}
          </button>
        </div>
      </div>
    </section>
  );
}

/* ── Styles ── */

const cardStyle = {
  background: "var(--bg-card)",
  border: "1px solid var(--border)",
  borderRadius: "var(--radius-xl)",
  padding: 28,
  position: "relative",
  overflow: "hidden",
  transition: "all 0.3s ease",
};

const headerRow = {
  display: "flex",
  alignItems: "center",
  justifyContent: "space-between",
  marginBottom: 16,
};

const labelStyle = {
  fontFamily: "var(--font-mono)",
  fontSize: 12,
  color: "var(--text-muted)",
  textTransform: "uppercase",
  letterSpacing: "1.5px",
  display: "flex",
  alignItems: "center",
  gap: 8,
};

const dotStyle = {
  width: 6,
  height: 6,
  borderRadius: "50%",
  background: "var(--accent-green)",
  display: "inline-block",
  animation: "pulseDot 2s infinite",
};

const charCountStyle = {
  fontFamily: "var(--font-mono)",
  fontSize: 12,
  color: "var(--text-muted)",
};

const textareaStyle = {
  width: "100%",
  minHeight: 180,
  background: "var(--bg-primary)",
  border: "1px solid var(--border)",
  borderRadius: "var(--radius-md)",
  padding: 18,
  color: "var(--text-primary)",
  fontFamily: "var(--font-body)",
  fontSize: 15,
  lineHeight: 1.7,
  resize: "vertical",
  outline: "none",
};

const actionsRow = {
  display: "flex",
  alignItems: "center",
  justifyContent: "space-between",
  marginTop: 18,
  gap: 12,
  flexWrap: "wrap",
};

const chipsContainer = {
  display: "flex",
  gap: 8,
  flexWrap: "wrap",
  flex: 1,
};

const chipStyle = {
  padding: "6px 14px",
  borderRadius: 100,
  border: "1px solid var(--border)",
  background: "transparent",
  color: "var(--text-muted)",
  fontSize: 12,
  cursor: "pointer",
  transition: "all 0.2s",
  fontFamily: "var(--font-body)",
  whiteSpace: "nowrap",
};

const analyzeBtn = {
  padding: "12px 32px",
  background: "var(--gradient-shield)",
  border: "none",
  borderRadius: "var(--radius-md)",
  color: "white",
  fontFamily: "var(--font-body)",
  fontWeight: 600,
  fontSize: 15,
  display: "flex",
  alignItems: "center",
  gap: 10,
  whiteSpace: "nowrap",
  transition: "all 0.3s",
};

const spinnerStyle = {
  width: 18,
  height: 18,
  border: "2px solid rgba(255,255,255,0.3)",
  borderTopColor: "white",
  borderRadius: "50%",
  display: "inline-block",
  animation: "spin 0.8s linear infinite",
};
