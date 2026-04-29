import { useState, useEffect } from 'react';

export default function Dashboard() {
  const [metrics, setMetrics] = useState({
    total_requests: 0,
    blocked_requests: 0,
    policy_violations: 0,
    avg_latency_ms: 0,
    events: []
  });

  const fetchMetrics = async () => {
    try {
      const response = await fetch(`${import.meta.env.VITE_API_URL || 'http://localhost:8000'}/monitoring/metrics`, {
        headers: {
          'X-Api-Key': 'admin-key-123'
        }
      });
      if (response.ok) {
        const data = await response.json();
        setMetrics(data);
      }
    } catch (err) {
      console.error('Failed to fetch metrics', err);
    }
  };

  useEffect(() => {
    fetchMetrics();
    const interval = setInterval(fetchMetrics, 2000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div>
      <h1>LLM Security Gateway 🛡️</h1>
      <p style={{ color: '#94a3b8' }}>Real-time Monitoring Dashboard</p>
      
      <div className="grid">
        <div className="card metric">
          <div className="metric-label">Total Requests</div>
          <div className="metric-value">{metrics.total_requests}</div>
        </div>
        <div className="card metric">
          <div className="metric-label" style={{ color: '#f87171' }}>Blocked</div>
          <div className="metric-value">{metrics.blocked_requests}</div>
        </div>
        <div className="card metric">
          <div className="metric-label" style={{ color: '#fbbf24' }}>Violations</div>
          <div className="metric-value">{metrics.policy_violations}</div>
        </div>
        <div className="card metric">
          <div className="metric-label" style={{ color: '#4ade80' }}>Latency (ms)</div>
          <div className="metric-value">{metrics.avg_latency_ms}</div>
        </div>
      </div>

      <div className="card" style={{ marginTop: '2rem' }}>
        <h2 style={{ textAlign: 'left', margin: '0 0 1rem 0' }}>Recent Security Events</h2>
        <div className="events-list">
          {metrics.events.length === 0 ? (
            <p style={{ color: '#94a3b8' }}>No recent events.</p>
          ) : (
            metrics.events.slice().reverse().map((event, idx) => (
              <div key={idx} className="event-item">
                <span style={{ color: '#f87171', fontWeight: 'bold' }}>[{event.type || 'BLOCK'}]</span>
                {' '} - {event.reason || 'Safety Policy Violated'}
              </div>
            ))
          )}
        </div>
      </div>
    </div>
  );
}
