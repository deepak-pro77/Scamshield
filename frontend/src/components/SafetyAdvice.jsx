import React from "react";

export default function SafetyAdvice({ advice }) {
  if (!advice || advice.length === 0) return null;

  return (
    <div style={cardStyle}>
      <div style={titleStyle}>
        <span style={{ fontSize: 14 }}>🛡️</span> Recommended Actions
      </div>
      <ul style={{ listStyle: "none", display: "flex", flexDirection: "column", gap: 10 }}>
        {advice.map((item, i) => (
          <li key={i} style={itemStyle}>
            <span style={iconStyle}>{item.icon}</span>
            <span style={textStyle}>{item.text}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}

const cardStyle = {
  background: "var(--bg-card)",
  border: "1px solid var(--border)",
  borderRadius: "var(--radius-lg)",
  padding: 24,
  marginBottom: 20,
};

const titleStyle = {
  fontFamily: "var(--font-mono)",
  fontSize: 11,
  textTransform: "uppercase",
  letterSpacing: "1.5px",
  color: "var(--text-muted)",
  marginBottom: 14,
  display: "flex",
  alignItems: "center",
  gap: 8,
};

const itemStyle = {
  display: "flex",
  alignItems: "flex-start",
  gap: 10,
  padding: "10px 14px",
  background: "rgba(59,130,246,0.06)",
  border: "1px solid rgba(59,130,246,0.12)",
  borderRadius: "var(--radius-sm)",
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
