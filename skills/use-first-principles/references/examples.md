# Example patterns

These are illustrative prompts, not factual claims about the user's workplace.

## Understand — "Explain a message queue from first principles"

Start with the goal: let work be produced and consumed at different times. Show producer → stored message → consumer, plus when an acknowledgement removes or advances work (depending on queue semantics). Foundations: producer, payload, buffer/state, consumer, delivery semantics. Separate confirmed conceptual properties from implementation-specific assumptions about persistence, ordering, retries or exactly-once effects. End with a simple example of work accumulating faster than consumption and a question about what happens when a consumer fails.

## Solve — "Our delivery process takes too long"

Define lead time and the desired outcome. Break into time spent working versus waiting, map possible causes such as review queues or feedback delay, and ask for actual process measurements. Do not treat suspected bottlenecks as confirmed. Compare a minimum viable process under quality/compliance constraints with the current process. Test a change on a small set of comparable work items.

## Decide — "Do we need a new orchestration platform?"

Separate platform from goal (reliable recurring job execution). Given constraints and unknown workload requirements, diagram trigger, execute, state and recovery. Challenge the assumption that introducing a new engine is necessary. Compare reusing existing tools, a lightweight runner and a dedicated engine only on evidence-backed or explicitly qualitative criteria. Propose a representative failure/retry test.
