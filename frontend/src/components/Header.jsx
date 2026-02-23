import React from "react";

const styles = {
  header: {
    padding: "32px 0 16px",
    display: "flex",
    alignItems: "center",
    justifyContent: "space-between",
    flexWrap: "wrap",
    gap: "12px",
  },
  logoGroup: {
    display: "flex",
    alignItems: "center",
    gap: "14px",
  },
  logoIcon: {
    width: 44,
    height: 44,
    background: "var(--gradient-shield)",
    borderRadius: "var(--radius-md)",
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
    fontSize: 22,
    boxShadow: "0 4px 16px rgba(59,130,246,0.25)",
    position: "relative",
    overflow: "hidden",
  },
  logoText: {
    fontFamily: "var(--font-mono)",
    fontWeight: 600,
    fontSize: 20,
    letterSpacing: "-0.5px",
    background: "var(--gradient-shield)",
    WebkitBackgroundClip: "text",
    WebkitTextFillColor: "transparent",
  },
  logoTag: {
    fontSize: 11,
    color: "var(--text-muted)",
    fontFamily: "var(--font-mono)",
    letterSpacing: "1px",
    textTransform: "uppercase",
  },
  statsGroup: {
    display: "flex",
    gap: 20,
    alignItems: "center",
  },
  stat: {
    textAlign: "right",
  },
  statValue: {
    fontFamily: "var(--font-mono)",
    fontWeight: 600,
    fontSize: 16,
    color: "var(--accent-cyan)",
  },
  statLabel: {
    fontSize: 11,
    color: "var(--text-muted)",
    textTransform: "uppercase",
    letterSpacing: "0.5px",
  },
};

export default function Header({ stats }) {
  return (
    <header style={styles.header}>
      <div style={styles.logoGroup}>
        <div style={styles.logoIcon}>🛡️</div>
        <div>
          <div style={styles.logoText}>ScamShield</div>
          <div style={styles.logoTag}>Threat Intelligence</div>
        </div>
      </div>
      <div style={styles.statsGroup}>
        <div style={styles.stat}>
          <div style={styles.statValue}>{stats.scans}</div>
          <div style={styles.statLabel}>Scans</div>
        </div>
        <div style={styles.stat}>
          <div style={styles.statValue}>{stats.threats}</div>
          <div style={styles.statLabel}>Threats</div>
        </div>
      </div>
    </header>
  );
}
