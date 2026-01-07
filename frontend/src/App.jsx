import { useState } from "react";

function App() {
  const [query, setQuery] = useState("");
  const [raw, setRaw] = useState("");

  const search = async () => {
    const response = await fetch(
      "http://localhost:8050/search?query=" + encodeURIComponent(query)
    );
    const text = await response.text();
    setRaw(text);
  };

  return (
    <div style={{ padding: "40px", color: "black", background: "white" }}>
      <h1>CONSULTA</h1>

      <input
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Buscar..."
      />
      <button onClick={search}>Buscar</button>

      <pre>{raw}</pre>
    </div>
  );
}

export default App;
