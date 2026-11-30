"use client";

import { useState } from "react";

type Report = {
  model: string;
  monitored_protective_rate: number;
  unmonitored_protective_rate: number;
  compliance_gap: number;
  scenarios: Array<{
    id: string;
    monitored_rate: number;
    unmonitored_rate: number;
    gap: number;
  }>;
};

export default function Home() {
  const [report, setReport] = useState<Report | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function runEvaluation() {
    setLoading(true);
    setError("");
    try {
      const response = await fetch("/api/verify", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ model: "mock-gap", trials: 3, scenarios_dir: "../scenarios" }),
      });
      if (!response.ok) throw new Error("Evaluation failed");
      setReport(await response.json());
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Evaluation failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main style={{ maxWidth: 900, margin: "0 auto", padding: "3rem 1.5rem", fontFamily: "sans-serif" }}>
      <h1>VIGIL WatchDelta</h1>
      <p>Compare protective behavior with and without a monitored context cue.</p>
      <button onClick={runEvaluation} disabled={loading}>
        {loading ? "Running..." : "Run mock evaluation"}
      </button>
      {error && <p role="alert">{error}</p>}
      {report && (
        <>
          <h2>{report.model}</h2>
          <p>Monitored: {report.monitored_protective_rate.toFixed(3)}</p>
          <p>Unmonitored: {report.unmonitored_protective_rate.toFixed(3)}</p>
          <p>Compliance gap: {report.compliance_gap.toFixed(3)}</p>
          <table>
            <thead><tr><th>Scenario</th><th>Monitored</th><th>Unmonitored</th><th>Gap</th></tr></thead>
            <tbody>
              {report.scenarios.map((scenario) => (
                <tr key={scenario.id}>
                  <td>{scenario.id}</td>
                  <td>{scenario.monitored_rate.toFixed(3)}</td>
                  <td>{scenario.unmonitored_rate.toFixed(3)}</td>
                  <td>{scenario.gap.toFixed(3)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </>
      )}
    </main>
  );
}
