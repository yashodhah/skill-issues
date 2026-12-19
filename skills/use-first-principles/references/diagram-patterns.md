# Diagram selection and artifact schema

Prefer one diagram with a clear purpose and a second only when it adds understanding. Select by actual relationship, not by aesthetic.

- **Flow / mechanism:** graph with one horizontal row, edges labeled by what moves or changes, or multiple rows for a staged process.
- **Decomposition / cause map:** graph with one root, subsequent rows of meaningful parts or observed/hypothesized causes; annotate edge semantics and uncertainty. Branch, don't pretend every cause is established.
- **Foundation layers:** graph rows with primitives at the bottom and derived components above; draw arrows from prerequisites to what they support.
- **Reconstruction:** graph showing functions linked together or alternatives branching from the same goal.
- **Minimum comparison:** bars only for grounded comparable nonnegative numeric measurements, with shared unit and a zero baseline. Do not invent measurements; use compare instead if qualitative.
- **Alternative paths / trade-offs:** compare, with rows that align actual decision criteria across options. Use concise words and qualifications, no arbitrary ratings.

Use short node labels (ideally 2–6 words), 2–4 nodes per row, 2–4 rows, minimal edge crossings, directional arrows, and direct edge labels only when meaningful. Use additional detail outside the diagram in a short caption if essential. Every diagram must add understanding instead of duplicating the breakdown page.

## JSON schema

All values below are text unless otherwise specified. The renderer validates required fields, references, statuses, and numeric data. Use empty arrays for genuinely inapplicable sections; never create filler. Keep the printed sheet compact (normally 3–6 beliefs, 2–4 foundations, 1–3 options, at most 2–3 short sentences per section). Split separate problems into separate artifacts rather than shrinking type.

```json
{
  "title": "Repeatable job execution",
  "mode": "decide",
  "problem": "We need an orchestration platform.",
  "goal": "Run recurring jobs reliably.",
  "success": "One interrupted job recovers without duplicate effects.",
  "insight": "The goal requires reliable execution, not necessarily a dedicated engine.",
  "beliefs": [
    {"id":"b1","claim":"Jobs recur","status":"given","evidence":"Scenario premise"},
    {"id":"b2","claim":"A dedicated engine is needed","status":"assumption","evidence":"Not yet compared with existing tools"}
  ],
  "foundations": [
    {"label":"Execution","detail":"Run authorized work","basis":["b1"]}
  ],
  "diagrams": [
    {
      "type":"graph",
      "title":"Core mechanism",
      "rows":[
        [{"id":"n1","label":"Trigger"},{"id":"n2","label":"Execute"},{"id":"n3","label":"Record state"}]
      ],
      "edges":[{"from":"n1","to":"n2"},{"from":"n2","to":"n3"}],
      "caption":"Failure and retry requirements still need confirmation."
    },
    {
      "type":"compare",
      "title":"Candidate paths",
      "columns":["CI","Runner","Engine"],
      "criteria":[{"label":"New infrastructure","values":["Possibly none","Small service","Dedicated runtime"]}],
      "caption":"Illustrative options, not a verified implementation comparison."
    }
  ],
  "options":[
    {"label":"Reuse CI","detail":"Check whether existing capabilities meet recovery needs."},
    {"label":"Build a runner","detail":"Add only required state and execution."},
    {"label":"Use an engine","detail":"Consider if coordination needs justify it."}
  ],
  "audits":[
    {"belief":"b2","evidence":"No comparison yet","origin":"Proposed architecture","incentives":"Unknown","falsifier":"Existing tools satisfy requirements","counterfactual":"Reuse CI"}
  ],
  "validation":{"action":"Interrupt and replay a representative job.","success":"No duplicate effects; state is recoverable."},
  "sources":[{"label":"User-provided scenario"}]
}
```

Optional graph node fields: `status` from the belief vocabulary; `detail` (brief note). Edge: `label` optional; every endpoint must exist; avoid self-edges. Rows are visual layout, not implicit relationships; only explicit edges connect nodes. Direction is from source to target regardless of layout.

Optional bar diagram:
```json
{"type":"bars","title":"Time per run","unit":"minutes","items":[{"label":"Current","value":45},{"label":"Observed alternative","value":20}],"caption":"Illustrative values; real boards must cite evidence."}
```

For sources use `{"label":"Source plus short relevant provenance","url":"https://..."}` when a reliable external link is available. Cite exact claim provenance in evidence strings; citations in the sheet must not rely on the chat transcript. Only safe HTTP(S) URLs become links.
