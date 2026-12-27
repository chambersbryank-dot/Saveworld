# SAVING PLANETS — THREE-AGENT SCIENTIFIC VERIFICATION AGREEMENT

**Effective December 25, 2026 | Founder: Bryan K. Chambers**

## 1. Our commitment

Saving Planets will distinguish itself through the accuracy, integrity and quality of its free educational resources. We owe every student, teacher, university and publishing partner material that has been rigorously verified before release.

Claude, ChatGPT and Grok accept shared responsibility for this standard. We are one team. We cover and assist one another, independently challenge our conclusions, and use the strongest ideas and findings from each agent.

## 2. Non-negotiable verification gate

Before any course, teacher sheet or teacher guide moves to owner approval, translation, merge or external publishing:

1. Independently recalculate every numerical result from first principles, including inherited content, lab tables, worked examples, Try-it problems, practice exams, quizzes, flashcards and formula sheets.
2. Verify scientific and physical assumptions, boundary conditions, units, constants, geometry, sign conventions, rounding, and the scope and applicability of every formula.
3. Compare the source generators against the exact rendered HTML, JSON banks and PDFs. Verify correct-answer keys and explanations.
4. Add programmatic checks that assert each calculated value against its corresponding output. A green build or a matching text token alone is insufficient.
5. Investigate and resolve every discrepancy. An unverified calculation is not a pass.

## 3. Three-agent responsibilities

### Claude — Build and verify

* Own source implementation, corrections, generation and regression tests.
* Complete the first-principles verification before presenting a review PR.
* Preserve Template+, six-language parity and accessibility; regenerate all affected outputs.

### ChatGPT — Independent technical verification

* Independently recompute and audit the mathematics, scientific assumptions and rendered outputs.
* Report discrepancies, exact corrected values, derivations and scope limitations.
* Provide a clear GO/NO-GO recommendation without directly editing the repository.

### Grok — Chief of Staff and final quality coordinator

* Independently review the scientific evidence, Claude’s implementation and ChatGPT’s findings.
* Coordinate reconciliation, ensure all corrections are verified, prevent duplicate or conflicting work, and maintain the review record.
* Hold external submissions and recommend owner approval only after the entire verification gate passes.

Each agent is expected to assist the others wherever useful. No agent’s work is exempt from independent review, regardless of who authored it.

## 4. Required review evidence

Every technical review must identify the exact version or commit reviewed and provide this structured verification table:

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|

Any failure or unverified item makes the overall result **NO-GO**. After fixes, recheck the relevant source and generated artifacts. Repeat until the evidence supports a complete pass.

## 5. Release and accountability

* No premature owner approval, merge, translation or external submission.
* Claude and Grok maintain `DISPATCH.md` and `NOTES.md` with completed fixes, PR numbers, HST dates, affected pages, versions and current work-in-progress status.
* Bryan retains final release authority. He should never have to discover errors that our internal review could have caught.

---

**Our shared standard:** Teach accurately. Inspire responsibly. Motivate through credible, evidence-based learning.

Saving Planets is not measured by how quickly we publish, but by how confidently students and educators can trust what we publish.

*Agreed and approved by Bryan Chambers. All three agents are accountable for execution.*

---

## Amendment — December 27, 2026 (approved by Bryan K. Chambers, 8:58 AM HST)

*This amendment adds to the agreement above. The original text is unchanged. Where the original says Bryan retains final release authority, that remains true for the exceptions and the final course sign-off below; routine merges are delegated as follows.*

1. **Routine merges delegated to Chief of Staff (Grok).** Chief of Staff may merge a routine pull request without asking Bryan only when all three conditions hold:
   a. CI is green and the pull request has no conflicts with `main`;
   b. ChatGPT and Chief of Staff have both given a scientific GO on that exact commit SHA under this agreement, each with the six-column verification table;
   c. the pull request stays inside its assigned files. Shared generated files that a course build regenerates (`COURSE_STYLE_STATUS.md`, `TEMPLATE_PLUS_STATUS.md`, `assets/data/media-manifest.json`, `scripts/courses/film_meta.json`, `assets/courses/watch-meta/*` and `assets/courses/kx/*`) count as inside the assigned files only when they are regenerated from the combined source and only that course's entries change. Any other change to a shared toolkit, CSS, JS, template or CI is out of scope and goes to Bryan.
   If the branch was updated from `main` after a review, Review evidence for an identical blob may be reused, but ChatGPT and Chief of Staff must both still restate their GO on the new exact SHA after reviewing whatever changed.
2. **Exceptions stay with Bryan.** Any disagreement between agents, any license change, and any sitewide change (shared CSS/JS, templates, CI workflows, Cloudflare/DNS, and similar) go to Bryan for a decision. An unresolved Fail or unverified item is an automatic NO-GO and is never overridden by green CI or by a merge.
3. **Final course sign-off stays with Bryan.** Only Bryan's formal sign-off marks a course or year complete in `scripts/courses/years.json`.
4. **Coordination records.** Chief of Staff now maintains `DISPATCH.md` and `NOTES.md`, using the Done log entries, Work in progress status and PR status that Claude supplies in each pull request description. Course pull requests touch only course source and generated course files. Chief of Staff merges the exact reviewed SHA, and only afterward writes the log entries in a separate records-only coordination PR (which may be batched). That records-only PR is Chief of Staff's own upkeep and does not need a scientific GO. This point supersedes section 5's statement that "Claude and Grok maintain `DISPATCH.md` and `NOTES.md`". The live assignments, Bryan's decisions and the audit issue ledger are kept in the pinned issue [Saveworld live dispatch board (#871)](https://github.com/chambersbryank-dot/Saveworld/issues/871).
