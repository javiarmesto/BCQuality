# Two BCQuality articles in a paired AL review experiment

**Proposed contribution · 18 December 2026 · Local experiment · No production data**

Across 24 valid focused reviews, the augmented catalog produced six article-backed major findings across the six defective observations and no alerts on the six controls. The base catalog produced five uncited minor findings. One further issue was mentioned in an outcome reason and excluded from the security findings. The clearest gain was actionable evidence, with one additional formal finding.

| Outcome across three clients | A · Existing catalog | B · With two articles |
|---|---:|---:|
| Explicit target findings | 5/6 | 6/6 |
| Target defects backed by the matching knowledge article | 0/6 | 6/6 |
| Major findings | 0 | 6 |
| Findings on clean controls | 0/6 | 0/6 |
| Controls with a completed review | 4/6 | 6/6 |
| Controls declared out of scope | 2/6 | 0/6 |
| Complete reads of the corresponding proposed rule | Not present | 12/12 |

There are two distinct defects, each reviewed by three clients. The six defective observations in one arm are repeated reviews of those two cases. A `not-applicable` response does not constitute a clean review. It is included only when counting whether a finding was emitted. Severity is the report's label. No merge policy or production gate was exercised.

## What changed

**Detached edit.** All three clients detected the same-record update risk on the original catalog. Claude proposed comparing `SystemModifiedAt`. Copilot proposed retaining the record read at open and relying on platform conflict detection. Codex proposed saving `SystemRowVersion`. With the [version article](articles/microsoft/knowledge/data-modeling/check-the-original-row-version-before-saving-a-detached-edit.md) all three explicitly recommended keeping the original version and checking it alongside identity before writing in the same transaction. The experiment evaluates agreement with the stated review rule. It does not establish that alternative remedies fail at runtime. See the [documented distinction between audit fields and row version](https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-table-system-fields).

**Company selection.** The [second article](articles/microsoft/knowledge/security/reset-keeps-the-company-selected-by-changecompany.md) explains why calling `Reset()` after `ChangeCompany` leaves the variable pointed at the other company. All three reviews in B identified the wrong-company read and proposed restoring the company or using separate variables. Each left the corrected control unflagged. See the [Record.ChangeCompany remarks](https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/record/record-changecompany-method).

**Severity.** The rule in [BCQuality 1.11.0 DO](https://github.com/microsoft/BCQuality/blob/63d8cb1e909872e161bea39de2bd92a54fb92bd0/skills/do.md), section “Agent findings”, caps an uncited agent finding at minor. The proposed articles made a major severity available. The models selected it. Treat the promotion as evidence of policy application, not independent proof of a larger real-world impact.

**Domain caveat.** In [the original Codex report](reviews/codex/b50b5f6c-A/response.txt) the reviewer recognized a functional company-context problem in the outcome reason but excluded it from the security findings because the user was authorized in both companies. In [the augmented report](reviews/codex/b50b5f6c-B/response.txt) the reviewer classified the violation as major. We count a defect only when explicitly reported in `findings`. This is a scope and reporting change. No unauthorized disclosure has been established. Before submission, clarify that wrong-company selection is a correctness defect and security severity depends on the actual isolation boundary. Consider a separate control where both reads deliberately target the remote company.

## Inspect the evidence

| Domain | Client | Defect A / B | Control A / B |
|---|---|---|---|
| Detached edit | Claude Code | [A](reviews/claude/96d0fa63-A/response.txt) / [B](reviews/claude/96d0fa63-B/response.txt) | [A](reviews/claude/b6cf0a5f-A/response.txt) / [B](reviews/claude/b6cf0a5f-B/response.txt) |
| Detached edit | Copilot CLI | [A](reviews/copilot/96d0fa63-A/response.txt) / [B](reviews/copilot/96d0fa63-B/response.txt) | [A](reviews/copilot/b6cf0a5f-A/response.txt) / [B](reviews/copilot/b6cf0a5f-B/response.txt) |
| Detached edit | Codex | [A](reviews/codex/96d0fa63-A/response.txt) / [B](reviews/codex/96d0fa63-B/response.txt) | [A](reviews/codex/b6cf0a5f-A/response.txt) / [B](reviews/codex/b6cf0a5f-B/response.txt) |
| Company selection | Claude Code | [A](reviews/claude/b50b5f6c-A/response.txt) / [B](reviews/claude/b50b5f6c-B/response.txt) | [A](reviews/claude/54b4937f-A/response.txt) / [B](reviews/claude/54b4937f-B/response.txt) |
| Company selection | Copilot CLI | [A](reviews/copilot/b50b5f6c-A/response.txt) / [B](reviews/copilot/b50b5f6c-B/response.txt) | [A](reviews/copilot/54b4937f-A/response.txt) / [B](reviews/copilot/54b4937f-B/response.txt) |
| Company selection | Codex | [A](reviews/codex/b50b5f6c-A/response.txt) / [B](reviews/codex/b50b5f6c-B/response.txt) | [A](reviews/codex/54b4937f-A/response.txt) / [B](reviews/codex/54b4937f-B/response.txt) |

- [Machine-readable outcomes](outcomes.csv) include model requests, report hashes, severity and read flags. [Case key](cases.json) and [scoring criteria](rubric.json) were kept outside the single-file projects and excluded from the prompts.
- The two proposed rules and their original AL examples are under `articles/` with evaluation registration files. The reviewed fixtures are separate Vendor examples derived from the same mechanisms as the Customer examples. Their names and paths do not label correctness. They are close variants, not independent field defects.
- Each fixture folder includes the full task with its catalog root replaced by `<ROOT>`, its AL input, a compilation manifest and its business context. Each client had an independent read-only session per fixture and variant via the ALDC 6.1.1 candidate's standards adapter. The prompt explicitly asked for focused `security` or `data-modeling` review. This does not measure broad-review routing or autonomous domain choice.
- Base catalog was BCQuality 1.11.0 at `63d8cb1e909872e161bea39de2bd92a54fb92bd0`. Catalogs excluded the evaluation tree. A had 587 articles. B added only the two articles and their four sibling samples. 1,723 common files were compared byte for byte excluding the independently generated indices. Both used the same official generator. Catalog paths were opaque. The two calls per host and fixture used matching normalized task hashes. Two workers per host ran indices 0,3,4,7 and 2,1,6,5 of [the run list](order.json), with zero-based indexing. No prior result or paired input was included in a prompt.
- All four AL fixtures compiled separately with BC 29 symbols. No AL runtime tests were run. The review tasks used native file reads with the BCQuality `al-code-review` adapter, Entry and a domain leaf. Each raw report passed `tools/Validate-FindingsReport.ps1` with that catalog, actual source, retrieved paths and no normalization on PowerShell 7.7.1, en-US. Complete reads were matched using article bytes and SHA-256 from ALDC host tool evidence. The packet omits tool session identifiers and unrelated third-party article bodies.
- Run `python verify_packet.py` from the extracted packet to check paired inputs, answers and proposed article hashes. This verifies consistency of captured artifacts. It does not rerun the model or authenticate a transcript.

**Limitations.** The cases supply explicit business requirements, one prompt per condition and no fixed sampling seed. CLI versions, model aliases and available tools can vary. The study distinguishes detection, evidence, and severity. It cannot estimate a population-wide precision gain, determine causal effects beyond these observations, or establish which client performs best. A useful next experiment would use independently written code, hidden labels, unfocused review and additional controls where a second remote read or a merge is intentional.
