import { useState } from "react";
import { createDownload } from "../services/api";

export default function DownloadForm() {
  const [url, setUrl] = useState("");
  const [status, setStatus] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setStatus("Enviando...");

    try {
      const res = await createDownload(url, false);
      setStatus(`Job creado: ${res.job_id}`);
    } catch (err) {
      setStatus("Error");
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input
        type="text"
        placeholder="URL de YouTube"
        value={url}
        onChange={(e) => setUrl(e.target.value)}
      />
      <button type="submit">Descargar</button>
      <p>{status}</p>
    </form>
  );
}