# E1 remaining audit protocol

Population: the 258 historical pairs from the immutable paper runtime
`operations.csv` (301 original rows; 43 pairs already recorded by the staged
E1 replay in the parent workspace). Source fixture and implementation revision:
`4e731c6b0481b6a36e74ea8baeb0343d38a2b836`. This is a separate cohort and
never revises the historical 301-pair denominator or its performance verdicts.

For every pair, use exact historical benchmark class, operation and parameter ID,
and preserve fixture, timed callable, exception, return type and caller-visible
state. Compare only after predeclaring a fixture-specific consumer contract:
typed structural equality for object trees, exact bytes/text where the API
contracts a string, protocol-defined semantics and explicit unsupported or
unverified status when no defensible contract is established. Never coerce
types or mask differences merely to get agreement. Unknown, missing reference
pins, unavailable environments, network-dependent or stateful workloads are
not silently accepted: retain `unverified` or `not_replayable` with evidence.
Independent import identity is checked for each implementation and reference
callable. No production code is modified.
