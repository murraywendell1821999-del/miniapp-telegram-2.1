# frontend/src/App.jsx (keep simple UI, no change)
import React from 'react';
import axios from 'axios';

export default function App() {
  const [msg, setMsg] = React.useState('');
  const [reply, setReply] = React.useState('');

  const send = async () => {
    const res = await axios.post('/api/ping');
    setReply(`API OK: ${JSON.stringify(res.data)}`);
  };

  return (
    <div style={{ padding: '2rem', fontFamily: 'sans-serif' }}>
      <h1>Echo TMA Frontend Skeleton</h1>
      <button onClick={send}>Check backend</button>
      <pre>{reply}</pre>
    </div>
  );
}
