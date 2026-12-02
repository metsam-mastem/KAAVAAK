# KAAVAAK Source Scouting and Discovery Workflow

**Document ID:** KAAVAAK-GOV-SRC-0001  
**Version:** 0.1.0  
**Status:** FOUNDATION BASELINE

## Semantic identity

**KAAVAAK (کاوک)** means the small explorer/scout. Its first responsibility is to discover, locate, classify and qualify authoritative aerospace and aviation knowledge sources. The knowledge atlas is the durable map produced by that scouting work.

Discovery is not ingestion. Ingestion is not verification. Verification is not engineering approval.

## Scouting lifecycle

1. **Define the search mission:** domain, aircraft/platform, system, jurisdiction, source type, time horizon and intended use.
2. **Scout candidate sources:** prefer the issuing authority, regulator, manufacturer, standards body, university or rights-holder.
3. **Capture the candidate:** create a unique candidate ID in `CATALOGUE/SOURCE_DISCOVERY_QUEUE.csv`.
4. **Verify origin:** confirm publisher identity, official URL, exact title, designation, revision and publication/effective date.
5. **Classify applicability:** map platform, system, jurisdiction, lifecycle phase and technical domain.
6. **Review access and rights:** determine public, restricted, paid, licensed and redistribution conditions.
7. **Assess source quality:** authority, currency, scope, completeness, supersession and known limitations.
8. **Route to ingestion:** only qualified candidates move to the existing [Ingestion and Verification workflow](INGESTION_AND_VERIFICATION.md).
9. **Close the scout record:** accepted, rejected, duplicate, superseded, access-restricted or further-review-required, with rationale.

## Discovery statuses

- `CANDIDATE` — discovered but not checked.
- `ORIGIN_VERIFIED` — publisher and source location confirmed.
- `SCOPE_REVIEWED` — technical and jurisdictional applicability classified.
- `RIGHTS_REVIEW_REQUIRED` — rights unresolved; do not download or redistribute.
- `READY_FOR_INGESTION` — eligible for the ingestion workflow.
- `REJECTED` — unsuitable, unreliable or out of scope.
- `DUPLICATE` — same source already registered.
- `SUPERSEDED` — replaced by a newer source or revision.

## Search and evidence rules

- Search official catalogues first; secondary sources help discover, not authenticate.
- Record the exact URL and access date; do not invent titles or revisions.
- A search result snippet is not source verification.
- Keep source rights separate from technical quality and regulatory applicability.
- Never download or redistribute paid standards, controlled manuals or restricted technical data without permission.
- No source becomes approved design, maintenance or repair data through scouting.

## Output

A scout mission produces a candidate queue update, a short source-discovery record, and a traceable route to the source register or an explicit rejection reason.
