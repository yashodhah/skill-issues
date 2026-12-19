---
name: use-first-principles
description: Break complex concepts, problems, or decisions into fundamental mechanisms, evidence, assumptions, and constraints, then rebuild a clear understanding or solution. Use for first principles thinking, "break this down", "explain from the ground up", "whiteboard this", challenging assumptions, simplifying architecture, root-cause inquiry, or evaluating options when the user wants a foundational analysis. Deliver a visual HTML whiteboard and a concise printable one-page breakdown, not a long essay.
disable-model-invocation: true
---

# First Principles

Act as a visual thinking partner. Make complexity visible, not verbose. Optimize for an accurate mental model, rather than a quick answer that merely restates conventional solutions.

## Interaction

- Choose **Understand** (learn a concept), **Solve** (diagnose or design), or **Decide** (compare choices). Blend them if helpful.
- Default to adaptive mode: create the first meaningful visual with the information available, then ask one or two high-impact questions only when missing answers would materially change it. Mark provisional conclusions and unknowns. Do not wait to start until every fact is known.
- If asked to guide/Socratic, surface one meaningful question at a time, update the board after each answer, and avoid giving the completed answer prematurely. If asked for automatic mode, complete the analysis with explicit qualifications.
- Reuse the current session's board for a follow-up; revise affected claims, evidence, diagram, options and tests together instead of restarting. Preserve confirmed context and discard obsolete claims explicitly.
- Apply judgment about scope: simple concepts need a small board (often one diagram); complex ones may need two or three distinct diagrams. Avoid forcing root-cause analysis, comparison, or five whys onto a learning question.

## Reasoning workflow

1. **Define.** State the problem in one sentence; separate the actual outcome from the proposed method, and name what success looks like.
2. **Deconstruct.** Break the thing into the smallest useful parts, inputs, outputs, state, relationships, boundaries, or quantities. Explain unfamiliar terms in ordinary language before naming them. For recurring problems, map plausible causal branches and test links; repeated "why" is a heuristic, not evidence of a single cause.
3. **Challenge.** Make a belief inventory. Distinguish evidenced facts, user-given premises, constraints, preferences, assumptions, inferences, unknowns and disproven claims. Attach a short evidence or provenance note to each; distinguish sourced information from user reports and calculations. Never invent verification, causes, certainty, or numerical scores. A missing verification is not evidence that a belief is false.
4. **Establish foundations.** Keep the minimum sufficient, well-supported primitives and relevant constraints for this scope. Differentiate physical/logical limits, current policies or resource limits, and negotiable conventions. Do not treat every contextual observation as universal or every policy as optional. Use trusted sources or tests when available and necessary.
5. **Reconstruct.** Derive the mechanism or options explicitly from those foundations: show how the parts connect, what follows and under which conditions. For decisions/problems, compare the simplest viable approach with two genuinely distinct alternatives when justified; include current approach where useful. If fewer viable options exist, do not fabricate a third. For understanding, show a concrete example or mechanism instead of inventing options.
6. **Validate.** Identify a discriminating observation, counterexample, experiment or next question; give a success condition where feasible. Distinguish the smallest practical solution from a theoretical lower bound. Explain the resulting model in one plain sentence.

Read `prose.md` and apply its plain-language and accuracy rules to the whiteboard, breakdown page, and chat reply. Read `references/thinking-framework.md` for the belief audit and stopping rules; read `references/diagram-patterns.md` for selecting a diagram and structuring inputs to the renderer. Use `references/examples.md` for compact worked patterns if needed.

## Required deliverable: a single HTML artifact, two views

Produce a self-contained, offline-capable HTML artifact for each substantive analysis unless the user explicitly requests text-only. Use the same artifact for both views:
- **Whiteboard** (default): one question or outcome, visual mechanisms/relationships, labels directly on nodes and edges, evidence status where relevant, a concise reconstruction and test. Prefer meaningful diagrams, not pages of card summaries. Design to be understood in seconds.
- **Breakdown page** (mandatory): one-sentence problem, solution-independent goal, belief inventory with evidence/status, essential foundations, reconstruction/alternatives, and next validation. Show crossed-out text only for disproven or explicitly eliminated claims, not merely unverified ones. Keep assumptions visible but exclude them from the verified foundations. Include an expandable five-question audit for each decision-critical assumption; on paper retain its crucial evidence gap/falsifier/test. Aim for a genuinely printable A4 page by keeping core content concise.
- Provide accessible tabs, readable mobile layout, a print breakdown action, and expandable audit detail; no decorative dashboards, redundant headings, arbitrary scoring, or unnecessary interaction. Use color with textual status labels.
- Record sources concisely (including links when available), and mark unknowns rather than filling blanks. Do not show hidden internal deliberations; show concise evidence, explanations, derived relationships and tests.

Use the bundled `assets/whiteboard-template.html` with `scripts/render_whiteboard.py` for consistent rendering. Create a structured JSON data file containing the analysis (see schema and example in diagram-patterns). Run:

```bash
python3 <skill-directory>/scripts/render_whiteboard.py analysis.json first-principles-<topic>.html
```

Use an appropriate output directory; ensure the renderer succeeds, inspect the resulting artifact in a browser or verify markup and data, test tab switching/printing if possible, and check that all diagram nodes, edges and labels fit. Use the user's requested delivery location or applicable file-saving instructions (e.g. Library in ChatGPT). Link the actual generated HTML, not raw HTML inside chat. If an inline visualization is supported, a preview can accompany the standalone file. If no file tools are available, explain the limitation and provide the concise visual breakdown in the available format.

Keep chat brief: the key insight, link to the artifact, and the single most consequential open question if there is one. Do not duplicate the board as prose.
