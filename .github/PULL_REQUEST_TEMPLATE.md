<!--
Fill every section. tools/check_pr_evidence.py reads this description on every push and
posts one summary comment. Headings must stay as they are. Rules: AGENTS.md.
Keep the PR as a draft until the evidence check passes on the current head.
-->

## Summary

<!-- What changed and why, in plain sentences. Scope: which repository paths. -->

## Work package

<!-- Issue link of the work package or contract change request, e.g. #123. -->

## Integration Gate

<!-- What already existed (open PRs, branches, upstream packages), what you reused,
what you rejected and why. -->

## Tests

<!-- Test added or changed, and the run that fails when the change is reverted.
Report counts, e.g. "Ran 42 tests, 0 skipped". A run with zero tests fails the check. -->

## Evidence

Base SHA:
Head SHA:

```
<!-- exact commands you ran, one per line, with their result lines -->
```

## Dependencies

<!-- None, or each added, removed or upgraded dependency with licence and source. -->

## Decisions impact

<!-- Does this PR state, use or change a value, limit, exclusion or distinction held in
openAMRobot/.github decisions.yaml (the register)? Tick exactly one and fill it in.
The evidence check compares your answer with the values your diff touches. -->

- [ ] None: no register value is stated, used or changed.
- [ ] Consumer: uses or aligns with these entries, unchanged: <IDs>
- [ ] Change: needs a new or changed decision; change request #<issue> (entry: <ID or NEW>)

## Safety impact

<!-- None, or: motion / power / battery / actuator / safety I/O / E-stop / brake / contactor /
watchdog / motor-enable / charge-inhibit. Safety paths need two human approvals (ruleset) including the
platform lead. Telemetry and fixtures are not safety evidence. -->

## STATE.md

<!-- Updated, or "no change" with the reason. -->

## Not verified

<!-- Everything you could not run or check, and why. SKIP or BLOCKED is not PASS. -->

## AI disclosure

<!-- None, or the tool, what it produced and how you reviewed it. -->

## Contribution terms

### Intellectual property and provenance

- [ ] Every commit is signed off under the OpenAMRobot DCO.
- [ ] I am covered by an accepted Individual or Corporate Contributor Agreement.
- [ ] I have all required employer, university, client, sponsor, co-author, or institutional authorization.
- [ ] Third-party and material AI-assisted content is identified with source, licence, modifications, and notices.
- [ ] No unauthorized confidential, personal, proprietary, credential, or export-controlled information is included.
