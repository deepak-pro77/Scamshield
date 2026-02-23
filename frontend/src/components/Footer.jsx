import React from "react";

export default function Footer() {
  return (
    <footer style={footerStyle}>
      <p>
        ScamShield v1.0 — Built by <strong>Herold Williams</strong> &nbsp;|&nbsp;
        Protecting people from digital fraud.
      </p>
      <p style={{ marginTop: 6, fontSize: 11 }}>
        This tool provides risk analysis, not legal advice. Always report
        confirmed scams to local authorities.
      </p>
    </footer>
  );
}

const footerStyle = {
  textAlign: "center",
  padding: "48px 0 32px",
  color: "var(--text-muted)",
  fontSize: 13,
  borderTop: "1px solid var(--border)",
  marginTop: 40,
};
