import React, { useRef, useEffect } from "react";
import ScoreRing from "./ScoreRing";
import RedFlags from "./RedFlags";
import ThreatClassification from "./ThreatClassification";
import SafetyAdvice from "./SafetyAdvice";

export default function ResultsPanel({ result }) {
  const ref = useRef(null);

  useEffect(() => {
    if (result && ref.current) {
      ref.current.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }, [result]);

  if (!result) return null;

  return (
    <section ref={ref} className="animate-slide-up" style={{ marginTop: 32 }}>
      {/* Score */}
      <ScoreRing
        score={result.score}
        riskLevel={result.risk_level}
        summary={result.summary}
      />

      {/* Detail Grid */}
      <div style={gridStyle}>
        <RedFlags flags={result.red_flags} />
        <ThreatClassification
          scamType={result.scam_type}
          patternScores={result.pattern_scores}
        />
      </div>

      {/* Safety Advice */}
      <SafetyAdvice advice={result.safety_advice} />
    </section>
  );
}

const gridStyle = {
  display: "grid",
  gridTemplateColumns: "1fr 1fr",
  gap: 20,
  marginBottom: 20,
};

// Responsive handled via CSS media query in global.css if needed
