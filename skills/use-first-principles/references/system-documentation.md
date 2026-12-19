# Maintain a system document

Use one living Markdown document per system. Find it by system name in the project's documentation or the user's specified location. If none exists, start with `../assets/system-document-template.md` and save it to `docs/first-principles/<system>.md` by default. On follow-ups, edit the existing document in place. Keep the initial record as small as the available evidence allows.

## Record and connect claims

1. **Scope the system.** Record its purpose, boundaries, and the mechanism the current problem touches. Give each distinct problem an ID and a statement of the observed gap, desired outcome, and success condition.
2. **Register the claims.** Assign stable IDs such as `C01` so status and evidence can change while references stay valid. Use the statuses in `thinking-framework.md`. Record evidence or provenance and scope. Reuse a claim across problems when its statement and scope match. Give a materially different proposition, including a narrower replacement, a new ID and link it to the previous claim in the change history.
3. **Build the belief map.** Identify the few claims that serve as first principles at the chosen scope. Include binding constraints at the base where applicable and identify what makes them binding. Arrange assumptions and conclusions above their supports. Put immediate support IDs in each claim's **Depends on** field. Draw arrows from support to dependent claim. A claim can rely on several premises, including other assumptions, and can support more than one higher claim. Label provisional claims in the map. If two claims depend on each other as evidence, record the circular justification as a gap and identify an independent check.
4. **Give each problem its own Facts and Assumptions table.** Repeat the template's problem section for each problem. Use the same IDs as the claim register and show the statuses, immediate dependencies, and relevant evidence or next check. Include consequential constraints, inferences, and unknowns with their actual status. Maintain the register as the authoritative source and refresh any problem table that references a changed claim.
5. **Update the reasoning when evidence arrives.** Record the evidence, amend affected register entries, and follow their dependencies upward. Update the maps and problem tables and revisit the decisions and tests that rely on the changed claims. Mark affected conclusions and decisions for review when the implications are unresolved. Add a dated history entry for material changes, including what prompted them and which IDs were affected.

For a large system, the claim register holds the full set of recorded relationships. Give each active problem a map of its relevant chain so the foundations and affected decisions can be read together. Use a short text diagram or Mermaid depending on the document's rendering environment.

## Example across two sessions

**First session.** For `P01`, overnight imports are missing a 6 a.m. deadline. Under the current import policy, only flagged records require review (`C01`, binding constraint). The job logs show that the previous 30 overnight imports contained none (`C02`, fact). From that sample the team expects the next scheduled import to contain none (`C03`, assumption). Given that assumption and the policy, the team expects the next import to run without a reviewer (`C04`, inference). That expectation supports `D01`, scheduling the next overnight run without a reviewer. Other potential causes of delay remain open.

```text
                  C04 Inference
          Next run needs no reviewer
                   ↑          ↑
                   │    C03 Assumption
                   │    Next run has no flags
                   │          ↑
          C01 Constraint    C02 Fact
          Flags need review  No flags in 30 prior runs
```

### Facts and Assumptions for P01

| Claim ID and statement | Status | Depends on | Evidence or next check |
|---|---|---|---|
| C01 · Only flagged records require review | Constraint | — | Current import policy |
| C02 · The previous 30 overnight runs contained no flagged records | Fact | — | Job logs for those runs |
| C03 · The next scheduled run will contain no flagged records | Assumption | C02 | Check the flag count for that run |
| C04 · The next scheduled run will need no reviewer | Inference | C01, C03 | Check whether the run requests review |

**Second session.** The next run flags a record. Add the run log as a fact, mark the prediction in `C03` as disproven, and record that `C04` no longer follows. Update the map and problem table, reopen `D01` for future runs, and add a dated change entry. The earlier 30-run observation still supports the historical statement in `C02`. Check whether the review actually caused a deadline miss before claiming it did.
