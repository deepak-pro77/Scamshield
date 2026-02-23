import React, { useEffect, useState } from "react";

function getBarColor(score) {
  if (score >= 70) return "#ef4444";
  if (score >= 40) return "#f59e0b";
  if (score > 0) return "#3b82f6";
  return "#334155";
}

export default function ThreatClassification({ scamType, patternScores }) {
  const [animated, setAnimated] = useState(false);

  useEffect(() => {
    const timer = setTimeout(() => setAnimated(true), 200);
    return () => clearTimeout(timer);
  }, [patternScores]);

  return (
    <div style={cardStyle}>
      <div style={titleStyle}>
        <span style={{ fontSize: 14 }}>🔬</span> Threat Classification
      </div>

      {/* Scam type badge */}
      <div style={typeBadge}>
        <span style={{ fontSize: 18 }}>{scamType.icon}</span>
        <span>{scamType.type}</span>
        <span style={confidenceStyle}>{scamType.confidence}% confidence</span>
      </div>

      {/* Pattern bars */}
      <div style={{ display: "flex", flexDirection: "column", gap: 12, marginTop: 16 }}>
        {patternScores.map((ps) => (
          <div key={ps.category} style={{ display: "flex", flexDirection: "column", gap: 6 }}>
            <div style={barLabelRow}>
              <span style={{ color: "var(--text-secondary)", fontSize: 12 }}>
                {ps.label}
              </span>
              <span style={barValueStyle}>{ps.score}%</span>
            </div>
            <div style={barTrack}>
              <div
                style={{
                  ...barFill,
                  width: animated ? `${ps.score}%` : "0%",
                  background: getBarColor(ps.score),
                }}
              />
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

const cardStyle = {
  background: "var(--bg-card)",
  border: "1px solid var(--border)",
  borderRadius: "var(--radius-lg)",
  padding: 24,
};

const titleStyle = {
  fontFamily: "var(--font-mono)",
  fontSize: 11,
  textTransform: "uppercase",
  letterSpacing: "1.5px",
  color: "var(--text-muted)",
  marginBottom: 16,
  display: "flex",
  alignItems: "center",
  gap: 8,
};

const typeBadge = {
  display: "flex",
  alignItems: "center",
  gap: 8,
  padding: "10px 18px",
  background: "var(--surface)",
  borderRadius: "var(--radius-sm)",
  fontSize: 14,
  color: "var(--text-primary)",
  width: "100%",
};

const confidenceStyle = {
  marginLeft: "auto",
  fontFamily: "var(--font-mono)",
  fontSize: 11,
  color: "var(--text-muted)",
};

const barLabelRow = {
  display: "flex",
  justifyContent: "space-between",
};

const barValueStyle = {
  fontFamily: "var(--font-mono)",
  fontSize: 12,
  color: "var(--text-muted)",
};

const barTrack = {
  height: 6,
  background: "var(--surface)",
  borderRadius: 3,
  overflow: "hidden",
};

const barFill = {
  height: "100%",
  borderRadius: 3,
  transition: "width 1s cubic-bezier(0.4,0,0.2,1)",
};
