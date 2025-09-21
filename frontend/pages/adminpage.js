import React, { useEffect, useState } from "react";

export default function AdminPage() {
  const [items, setItems] = useState([]);

  useEffect(() => {
    (async () => {
      const res = await fetch("http://localhost:8000/admin/flagged");
      if (res.ok) setItems(await res.json());
    })();
  }, []);

  const remove = async (image_name) => {
    const res = await fetch("http://localhost:8000/auto-takedown", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ image_name, action: "remove" }),
    });
    if (res.ok) {
      alert("Requested removal");
      setItems((s) => s.filter((i) => i.image_name !== image_name));
    }
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>Admin — Flagged images</h2>
      {items.length === 0 && <p>No flagged items.</p>}
      <ul>
        {items.map((it) => (
          <li key={it.image_name}>
            <strong>{it.image_name}</strong> — misuse: {it.misuse_score}
            <button onClick={() => remove(it.image_name)}>Remove</button>
          </li>
        ))}
      </ul>
    </div>
  );
}
