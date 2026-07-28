"use client";

import { useState } from "react";

export default function Home() {
  const [teamSize, setTeamSize] = useState("");
  const [theme, setTheme] = useState("");
  const [experience, setExperience] = useState("");
  const [duration, setDuration] = useState("");
  const [stack, setStack] = useState("");

  const [loading, setLoading] = useState(false);
  const [errorMsg, setErrorMsg] = useState("");
  const [result, setResult] = useState(null);

  const generatePlan = async () => {
    setLoading(true);
    setErrorMsg("");
    setResult(null);

    try {
      const response = await fetch("http://localhost:8000/generate-plan", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          team_size: teamSize ? Number(teamSize) : 1,
          theme,
          experience,
          duration: duration ? Number(duration) : 24,
          preferred_stack: stack,
        }),
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(
          errorData.detail 
            ? JSON.stringify(errorData.detail) 
            : `Server returned status ${response.status}`
        );
      }

      const data = await response.json();
      console.log("Response data:", data);
      setResult(data);
    } catch (error) {
      console.error("Fetch Error:", error);
      setErrorMsg(error.message || "Failed to connect to backend server.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main style={{ padding: 40, fontFamily: "sans-serif" }}>
      <h1>Hackathon Co-Founder AI</h1>

      <div>
        <input
          placeholder="Team Size"
          type="number"
          value={teamSize}
          onChange={(e) => setTeamSize(e.target.value)}
        />
        <br /><br />

        <input
          placeholder="Theme"
          value={theme}
          onChange={(e) => setTheme(e.target.value)}
        />
        <br /><br />

        <input
          placeholder="Experience"
          value={experience}
          onChange={(e) => setExperience(e.target.value)}
        />
        <br /><br />

        <input
          placeholder="Duration (hours)"
          type="number"
          value={duration}
          onChange={(e) => setDuration(e.target.value)}
        />
        <br /><br />

        <input
          placeholder="Preferred Stack"
          value={stack}
          onChange={(e) => setStack(e.target.value)}
        />
        <br /><br />

        <button onClick={generatePlan} disabled={loading}>
          {loading ? "Generating Plan..." : "Generate Plan"}
        </button>
      </div>

      {errorMsg && (
        <div style={{ color: "red", marginTop: 20 }}>
          <strong>Error:</strong> {errorMsg}
        </div>
      )}

      {result && result.idea && (
        <div
          style={{
            marginTop: 20,
            border: "1px solid #444",
            borderRadius: 10,
            padding: 20,
            maxWidth: 700,
            lineHeight: 1.7,
          }}
        >
          <h2>{result.idea.title}</h2>

          <p>
            <strong>Description:</strong>
            <br />
            {result.idea.description}
          </p>

          <hr />

          <h3>Scores</h3>
          <p><strong>Innovation:</strong> {result.idea.innovation_score}/10</p>
          <p><strong>Feasibility:</strong> {result.idea.feasibility_score}/10</p>
          <p><strong>Portfolio Value:</strong> {result.idea.portfolio_score}/10</p>

          <hr />

          <h3>Technical Requirements</h3>
          <p><strong>Programming Languages:</strong></p>
          <ul>
            {result.idea.technical_requirements?.programming_languages?.map((lang, index) => (
              <li key={index}>{lang}</li>
            ))}
          </ul>

          <p><strong>Frameworks:</strong></p>
          <ul>
            {result.idea.technical_requirements?.frameworks?.map((framework, index) => (
              <li key={index}>{framework}</li>
            ))}
          </ul>

          <p><strong>Datasets:</strong></p>
          <ul>
            {result.idea.technical_requirements?.datasets?.map((dataset, index) => (
              <li key={index}>{dataset}</li>
            ))}
          </ul>

          {result.feasibility && (
            <>
              <hr />
              <h2>Feasibility Analysis</h2>
              <p><strong>Verdict:</strong> {result.feasibility.verdict}</p>
              <p><strong>Difficulty:</strong> {result.feasibility.difficulty}</p>
              <p><strong>Estimated Completion:</strong> {result.feasibility.estimated_completion}</p>

              <h3>Warnings</h3>
              <ul>
                {result.feasibility.warnings?.map((warning, idx) => (
                  <li key={idx}>{warning}</li>
                ))}
              </ul>

              <h3>Suggestions</h3>
              <ul>
                {result.feasibility.suggestions?.map((suggestion, idx) => (
                  <li key={idx}>{suggestion}</li>
                ))}
              </ul>
            </>
          )}
        </div>
      )}
    </main>
  );
}