import React, { useEffect, useState, useRef } from "react";

const CIRCUMFERENCE = 2 * Math.PI * 68;

function getColor(risk) {
  if (risk === "high") return "#ef4444";
  if (risk === "medium") return "#f59e0b";
  return "#10b981";
}

function getGlow(risk) {
  if (risk === "high") return "var(--glow-red)";
  if (risk === "medium") return "0 0 40px rgba(245,158,11,0.1)";
  return "var(--glow-green)";
}

function getRiskIcon(risk) {
  if (risk === "high") return "🔴";
  if (risk === "medium") return "🟡";
  return "🟢";
}

export default function ScoreRing({ score, riskLevel, summary }) {
  const [displayScore, setDisplayScore] = useState(0);
  const [offset, setOffset] = useState(CIRCUMFERENCE);
  const animRef = useRef(null);

  useEffect(() => {
    // Animate the ring
    const targetOffset = CIRCUMFERENCE - (score / 100) * CIRCUMFERENCE;
    requestAnimationFrame(() => setOffset(targetOffset));

    // Animate the number
    let current = 0;
    const step = Math.max(1, Math.floor(score / 40));
    function tick() {
      current += step;
      if (current >= score) {
        setDisplayScore(score);
        return;
      }
      setDisplayScore(current);
      animRef.current = requestAnimationFrame(tick);
    }
    animRef.current = requestAnimationFrame(tick);

    return () => cancelAnimationFrame(animRef.current);
  }, [score]);

  const color = getColor(riskLevel);
  const badgeClass = riskLevel;

  return (
    <div
      style={{
        ...cardStyle,
        borderColor: `${color}33`,
        boxShadow: getGlow(riskLevel),
      }}
    >
      {/* SVG Ring */}
      <div style={{ display: "inline-block", position: "relative", marginBottom: 20 }}>
        <svg width={160} height={160} viewBox="0 0 160 160" style={{ transform: "rotate(-90deg)" }}>
          <circle cx={80} cy={80} r={68} fill="none" stroke="var(--surface)" strokeWidth={10} />
          <circle
            cx={80} cy={80} r={68}
            fill="none"
            stroke={color}
            strokeWidth={10}
            strokeLinecap="round"
            strokeDasharray={CIRCUMFERENCE}
            strokeDashoffset={offset}
            style={{ transition: "stroke-dashoffset 1.2s cubic-bezier(0.4,0,0.2,1)" }}
          />
        </svg>
        <div style={scoreValueStyle}>
          {displayScore}
          <span style={{ fontSize: 18, color: "var(--text-muted)" }}>%</span>
        </div>
      </div>

      {/* Risk Badge */}
      <div>
        <span style={{ ...badgeStyle, ...badgeColors[badgeClass] }}>
          {getRiskIcon(riskLevel)} {riskLevel === "high" ? "High Risk" : riskLevel === "medium" ? "Medium Risk" : "Low Risk"}
        </span>
      </div>

      {/* Summary */}
      <p
        style={summaryStyle}
        dangerouslySetInnerHTML={{ __html: summary }}
      />
    </div>
  );
}

const cardStyle = {
  background: "var(--bg-card)",
  border: "1px solid var(--border)",
  borderRadius: "var(--radius-xl)",
  padding: 36,
  textAlign: "center",
  marginBottom: 20,
  position: "relative",
  overflow: "hidden",
};

const scoreValueStyle = {
  position: "absolute",
  top: "50%",
  left: "50%",
  transform: "translate(-50%, -50%)",
  fontFamily: "var(--font-mono)",
  fontWeight: 700,
  fontSize: 42,
};

const badgeStyle = {
  display: "inline-flex",
  alignItems: "center",
  gap: 8,
  padding: "8px 20px",
  borderRadius: 100,
  fontWeight: 600,
  fontSize: 14,
  textTransform: "uppercase",
  letterSpacing: "1px",
  marginBottom: 12,
};

const badgeColors = {
  high: {
    background: "rgba(239,68,68,0.12)",
    color: "var(--accent-red)",
    border: "1px solid rgba(239,68,68,0.25)",
  },
  medium: {
    background: "rgba(245,158,11,0.12)",
    color: "var(--accent-amber)",
    border: "1px solid rgba(245,158,11,0.25)",
  },
  low: {
    background: "rgba(16,185,129,0.12)",
    color: "var(--accent-green)",
    border: "1px solid rgba(16,185,129,0.25)",
  },
};

const summaryStyle = {
  color: "var(--text-secondary)",
  fontSize: 15,
  lineHeight: 1.6,
  maxWidth: 500,
  margin: "0 auto",
};
