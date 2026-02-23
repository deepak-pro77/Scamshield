import React from "react";

const styles = {
  hero: {
    textAlign: "center",
    padding: "48px 0 40px",
  },
  h1: {
    fontFamily: "var(--font-display)",
    fontWeight: 800,
    fontSize: "clamp(36px, 5vw, 56px)",
    lineHeight: 1.1,
    marginBottom: 16,
    letterSpacing: "-1px",
  },
  highlight: {
    background: "var(--gradient-shield)",
    WebkitBackgroundClip: "text",
    WebkitTextFillColor: "transparent",
  },
  subtitle: {
    fontSize: 17,
    color: "var(--text-secondary)",
    maxWidth: 560,
    margin: "0 auto",
    lineHeight: 1.6,
  },
};

export default function Hero() {
  return (
    <section style={styles.hero}>
      <h1 style={styles.h1}>
        Don't Get
        <br />
        <span style={styles.highlight}>Scammed</span>
      </h1>
      <p style={styles.subtitle}>
        Paste any suspicious message — email, text, job offer, or payment alert
        — and ScamShield will instantly analyze it for fraud signals.
      </p>
    </section>
  );
}
