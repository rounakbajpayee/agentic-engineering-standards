# INCIDENT RESPONSE

Purpose:
Execute structured recovery when a deployment or production system fails.

Checklist:
- Failure scope identified (service, data, users affected)
- Rollback path confirmed available
- Rollback decision made (rollback vs. hotfix forward)
- Stakeholders notified if user-facing impact
- Root cause identified before re-deploying

Rules:
- Prefer rollback over hotfix forward unless rollback is destructive to data.
- Do not re-deploy without a verified fix and passing verification.
- All incident actions must be logged with timestamp and rationale.

Process:
1. Detect — confirm failure via monitoring/logs, not assumption.
2. Scope — determine blast radius (which services, users, data affected).
3. Decide — rollback or hotfix forward (document the decision and reason).
4. Execute — run the Rollback Plan from the Operations artifact, or patch.
5. Verify — confirm system is healthy via monitoring and smoke tests.
6. Document — record timeline, root cause, and corrective action.

Output:
Incident Timeline
Root Cause
Corrective Action
Prevention Recommendation

Routing:
- If Actions require code or infrastructure modifications, yield execution back to the COORDINATOR and request it to initiate a new `implementation` or `operations` task for the fix.
