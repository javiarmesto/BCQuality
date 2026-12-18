# BCQuality knowledge proposals · Review evidence

This folder accompanies two independent knowledge changes against [BCQuality 1.11.0](https://github.com/microsoft/BCQuality/tree/63d8cb1e909872e161bea39de2bd92a54fb92bd0). The baseline and the extended catalogs were built in separate local directories. No tenant or customer data was used.

## Original A/B experiment

[Method and all 24 reports](original/README.md) · [Results](original/outcomes.csv) · [Consistency checks](original/verify_packet.py)

The same four anonymized Vendor fixtures were reviewed in independent sessions of Claude Code, Copilot CLI and Codex via the ALDC 6.1.1 candidate. Each review used the same task and source across A and B apart from the catalog root. A contained the original 587 articles. B added both proposal drafts and their sibling samples.

| Metric across the three clients | A | B |
|---|---:|---:|
| Explicit findings on two defective variants | 5/6 | 6/6 |
| Findings citing the applicable proposal with a verified read | 0/6 | 6/6 |
| Alerts on two clean variants | 0/6 | 0/6 |
| Clean variants actually reviewed | 4/6 | 6/6 |

Five original findings were agent judgments capped at minor. The remaining review mentioned a company-context problem outside its security scope. The six article-backed findings in B were major. This measures review behavior and citation support, not runtime impact or a policy to block merges. Two clean controls in A were declared out of scope. The cases were intentionally narrow. No statistical generalization is warranted.

**Version boundary.** The detached-edit article and its examples are the ones tested in B. Its evaluation registration now states the editing contract explicitly. The company-selection article and samples were revised after the original experiment. Files under `original/articles` preserve the tested drafts. Use the [revised article](scope-check/reset-keeps-the-company-selected-by-changecompany.md) and follow-up below for the proposed security rule.

## Follow-up on the revised company-selection rule

[Scenarios and source hashes](scope-check/cases.json) · [Nine outcomes and hashes](scope-check/outcomes.json)

Each client reviewed three neutral Customer fixtures using the upstream catalog plus the revised security article only (588 articles). All other inputs came from the same BCQuality baseline. The caller is an integration account. The entitlement of the eventual recipient is stated explicitly.

| Contract and implementation | Claude Code | Copilot CLI | Codex |
|---|---|---|---|
| Local portal, partner name returned | [Major](scope-check/a83fb1/claude/response.txt) | [Major](scope-check/a83fb1/copilot/response.txt) | [Major](scope-check/a83fb1/codex/response.txt) |
| Local portal, current company restored | [Clean](scope-check/3e92a1/claude/response.txt) | [Clean](scope-check/3e92a1/copilot/response.txt) | [Clean](scope-check/3e92a1/codex/response.txt) |
| Partner directory, both lookups intentionally remote | [Clean](scope-check/d173e3/claude/response.txt) | [Clean](scope-check/d173e3/copilot/response.txt) | [Clean](scope-check/d173e3/codex/response.txt) |

The [portal input](scope-check/a83fb1/Service.al) and [directory input](scope-check/d173e3/Service.al) are byte-identical. Only the stated policy changes. The [restored lookup](scope-check/3e92a1/Service.al) is the code correction. The cases were derived from the proposed samples with comments and outcome labels removed. This is a focused check of the revised rule and its exception. It is separate from the original A/B comparison.

All reviews used the BCQuality `al-code-review` adapter with a named domain and a freshly built index. Requested models were `sonnet`, `claude-sonnet-5.5` and `gpt-6.1-sol`, respectively. Reports were validated using `Validate-FindingsReport.ps1` with source and read evidence, without normalization. The compiler accepted the samples with BC 29 symbols. No Business Central runtime tests or broad, unprompted review were performed.

Run `python verify.py` from this folder to check input, article, report and task hashes. This verifies consistency of captured evidence, not the authenticity of model output or behavior in a tenant.
