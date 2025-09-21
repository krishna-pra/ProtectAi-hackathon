import React from "react";
import "./styles/App.css";

export default function App({ children }) {
  return (
    <div>
      <h1 style={{ textAlign: "center" }}>🚨 ProtectAI Frontend</h1>
      <div>{children}</div>
    </div>
  );
}
