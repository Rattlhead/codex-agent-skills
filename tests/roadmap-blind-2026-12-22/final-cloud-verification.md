# Final candidate vs cloud: read-only verification

Compared `final-candidate/plan-agent-work` with `cloud-before`. No skills modified; no external pages, installed manager/router, or holdout output examined.

## Findings

- **Registry: byte-exact PASS.** `cloud-before/references/sources.md` and `final-candidate/plan-agent-work/references/source-registry-legacy.md` both SHA-256 `eff1d23c89e819fb21f81d538901b644b5e51b93776dbe94761f258284f6b2b9`. All 51 entries, caveats and prior conflict table preserved. Final `references/sources.md:5–10` correctly identifies recovered registry as historical, not reverified or governing, and does not equate it with separate user research. Neither URLs nor historical claims were verified.
- **Concrete cloud rules restored:** research-first scope and conflicts in `references/planning.md:18`; consequential migration/recovery in `:43`; research provenance in `references/execution.md:33`; fair comparisons, held-out cases and independent runs in `:97–99`. These reflect cloud rules without reinstating cloud’s superseded one-document default, general direct-coordinator execution, or second status authority.
- **Responsibilities correctly routed, with an external dependency:** focused bug reproduction and regression at `references/execution.md:30` is routed to installed `code-verification`; independent review and correction/recheck at `references/delegation.md:61` to installed manager. This avoids a second independent workflow. Their actual downstream content and availability were not inspected in this comparison; hence equivalent coverage of the cloud’s exact bug-symptom and repeat-review detail cannot be independently certified. Manager unavailability is addressed at `SKILL.md:47–49`; code-verification is conditional “when applicable.”
- **Reference checks:** package-local paths and `planning.md#persist-one-plan-package` point to existing files/heading. Former hard-coded sibling manager links are gone: `references/delegation.md:48–50` and `SKILL.md:47–49` use installed skill discovery and manager-missing handling. No cloud-unsafe external *relative* package links found. Historical registry external URLs were preserved, not fetched; their present availability is unknown.
- **Optional context-selection nuance:** cloud `references/delegation.md:9` explicitly distinguishes clean reviewer context and fork when supported, including fork cost. Final candidate has bounded context and warns against assumed context transfer (`references/delegation.md:29–31,48`), but omits the specific clean-vs-fork choice. This is a minor omission unless the manager already owns it; manager was not examined.

## Limits

Static document comparison and path/hash checks only. No behavioral test, runtime or installation verification; no conclusion that every cloud rule is preserved or that source claims remain current.
