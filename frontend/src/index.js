import React from "react";
import ReactDOM from "react-dom/client";
import { BrowserRouter, Routes, Route, Link } from "react-router-dom";
import App from "./App";
import UploadPage from "./pages/UploadPage";
import AdminPage from "./pages/AdminPage";

const root = ReactDOM.createRoot(document.getElementById("root"));
root.render(
  <BrowserRouter>
    <App>
      <nav style={{ padding: "1rem", background: "#eee" }}>
        <Link to="/">Upload</Link> | <Link to="/admin">Admin</Link>
      </nav>
      <Routes>
        <Route path="/" element={<UploadPage />} />
        <Route path="/admin" element={<AdminPage />} />
      </Routes>
    </App>
  </BrowserRouter>
);
