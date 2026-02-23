import React from "react";

function getSeverityStyle(severity) {
  if (severity === "high") {
    return {
      background: "rgba(239,68,68,0.06)",
      border: "1px solid rgba(239,68,68,0.12)",
    };
  }
  if (severity === "medium") {
    return {
      background: "rgba(245,158,11,0.06)",
      border: "1px solid rgba(245,158,11,0.12)",
    };
  }
  return {
    background: "rgba(16,185,129,0.06)",
    border: "1px solid rgba(16,185,129,0.12)",
  };
}

function getSeverityIcon(severity) {
  if (severity === "high") return "🔴";
  if (severity === "medium") return "🟡";
  return "🟠";
}

export default function RedFlags({ flags }) {
  return (
    <div style={cardStyle}>
      <div style={titleStyle}>
        <span style={{ fontSize: 14 }}>🚩</span> Red Flags Detected
      </div>
      <ul style={{ listStyle: "none", display: "flex", flexDirection: "column", gap: 10 }}>
        {flags.length === 0 ? (
          <li style={{ ...itemStyle, ...safeStyle }}>
            <span style={iconStyle}>✅</span>
            <span style={textStyle}>
              <strong>No red flags detected.</strong> This message appears to be legitimate.
            </span>
          </li>
        ) : (
          flags.map((flag, i) => (
            <li
              key={i}
              style={{
                ...itemStyle,
                ...getSeverityStyle(flag.severity),
                animation: `flagIn 0.3s ease ${i * 0.1}s both`,
              }}
            >
              <span style={iconStyle}>{getSeverityIcon(flag.severity)}</span>
              <span style={textStyle}>
                <strong>{flag.label}:</strong> {flag.description}
              </span>
            </li>
          ))
        )}
      </ul>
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

const itemStyle = {
  display: "flex",
  alignItems: "flex-start",
  gap: 10,
  padding: "10px 14px",
  borderRadius: "var(--radius-sm)",
};

const safeStyle = {
  background: "rgba(16,185,129,0.06)",
  border: "1px solid rgba(16,185,129,0.12)",
};

const iconStyle = {
  fontSize: 16,
  flexShrink: 0,
  marginTop: 1,
};

const textStyle = {
  fontSize: 14,
  color: "var(--text-secondary)",
  lineHeight: 1.5,
};
