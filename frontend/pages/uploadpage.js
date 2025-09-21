import React, { useState } from "react";

export default function UploadPage() {
  const [file, setFile] = useState(null);
  const [status, setStatus] = useState("");
  const [result, setResult] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!file) return alert("Choose a file first");
    setStatus("Uploading...");

    const fd = new FormData();
    fd.append("file", file, file.name);

    try {
      const response = await fetch("/n8n/webhook/upload", {
  method: "POST",
  body: formData,
});
 data = await res.json();
      setResult(data);
      setStatus("Uploaded and analyzed ✅");
    } catch (err) {
      setStatus("Error: " + err.message);
    }
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>Upload an image</h2>
      <form onSubmit={handleSubmit}>
        <input
          type="file"
          accept="image/*"
          onChange={(e) => setFile(e.target.files[0])}
        />
        <button type="submit">Upload & Scan</button>
      </form>
      <p>{status}</p>
      {result && <pre>{JSON.stringify(result, null, 2)}</pre>}
    </div>
  );
}
