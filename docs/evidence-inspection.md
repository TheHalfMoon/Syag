# Inspect recorded relation evidence

Use the local CLI to examine the observations retained for each displayed connection:

```sh
syag explain "authenticate" --evidence
syag explain "authenticate" --evidence --all
```

Each record includes its stored classification (EXTRACTED, INFERRED,
AMBIGUOUS, or UNKNOWN), source file and location when present, and a
valid confidence score when recorded. Observations from additional sites
are included and duplicates are suppressed. At most 20 distinct records
are displayed for each connection, with an explicit omission count.
Without the flag, the existing explain output is unchanged.

These are stored graph observations, not independently verified facts.
The command does not read the cited source files, assert that a relation
is true, or grant authority to inferred content. It requires no model,
network request, or additional dependency.
