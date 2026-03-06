import React, { useState } from 'react';

export default function Dashboard() {
  const [url, setUrl] = useState('');
  const [loading, setLoading] = useState(false);

  const handleGenerate = async () => {
    setLoading(true);
    // Call Python API
    await fetch('http://localhost:8000/api/v1/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ collection_url: url, drive_folder_id: '123' })
    });
    alert('Pipeline started!');
    setLoading(false);
  };

  return (
    <div className="p-10">
      <h1 className="text-3xl font-bold mb-4">Fashion Motion AI</h1>
      <p className="mb-4">Turn your static product collection into Veo-generated fashion videos.</p>
      
      <input 
        type="text" 
        placeholder="Paste Collection URL (e.g. Shopify)" 
        className="border p-2 w-full mb-4"
        value={url}
        onChange={(e) => setUrl(e.target.value)}
      />
      
      <button 
        onClick={handleGenerate}
        disabled={loading}
        className="bg-black text-white px-4 py-2 rounded"
      >
        {loading ? 'Processing...' : 'Generate Videos'}
      </button>
    </div>
  );
}
