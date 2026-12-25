# Open tasks

Personal and cross-project to-dos. Monday tickets and project plans are tracked in their own places (see README.md).
Format: `- [ ] <task> [<ticket>] (due YYYY-MM-DD) (added YYYY-MM-DD) -> <plan link>`

## Jolieden Salon

Live plan status: `~/Projects/Jolieden_Salon/Tasks/README.md` ("Open now").

- [ ] Ask client the 2 Jolieden meeting questions (slot view for new appointment: me; waitlist creation: Raj sir), then note answers in the questions file (due 2026-12-21) (added 2026-12-21) -> ~/Projects/Jolieden_Salon/Docs/Client Meeting Questions 2026-12-21.md

- [ ] Front Desk is on hold until the client answers the walk-in and waitlist questions (walk-in start time/stylist/no-free-time/deposit; waitlist offer order, accept window, fallback, Book deposit, Add button). Add them to the questions file before the call (added 2026-12-21) -> ~/Projects/Jolieden_Salon/Tasks/admin-web/docs/11-front-desk-and-new-appointment-figma-sync.md (section 11)

- [ ] Ask Anant's PM for the waitlist tickets' IDs (7 told 2026-12-22), then give the commit message for the waitlist work; branch has migrations 0143-0146, origin/dev stops at 0142 (renumber check) (added 2026-12-22) -> ~/Projects/Jolieden_Salon/Tasks/admin-web/open/2026-12-22-new-appointment-time-modes-and-waitlist.md
- [ ] Cancel drawer: ask client about percentage fee (Figma shows 24h window, 50%), charging the fee to the card, and cancelling an Active booking (added 2026-12-22) -> ~/Projects/Jolieden_Salon/Tasks/admin-web/open/2026-12-22-cancel-drawer-reason-codes.md
- [ ] 56 local test failures from .env (BYPASS_OTP on etc.): test_config, test_environment_logging, test_middleware, test_llm_fakes_and_factory, test_otp; confirm they fail on clean dev too (added 2026-12-22)

- [ ] Front Desk is on dev (PR #130 merged 2026-12-24). Still open: ask PM for a ticket for the card capture (title "BE - Record card brand and last 4 on payments for the Front Desk popup") and reword the `[NA]` commit 089d56b; real test-mode deposit on dev to confirm the popup card (added 2026-12-24) -> ~/Projects/Jolieden_Salon/Tasks/admin-web/open/2026-12-23-card-used-on-payment-and-popup.md
- [ ] Tell frontend: build the public `/waitlist/offer/{token}` page (not an admin screen); walk-in timeline with first slot preselected (added 2026-12-24) -> ~/Projects/Jolieden_Salon/Tasks/admin-web/docs/19-front-desk-complete-integration.md
- [ ] Decide QR check-in at the Front Desk: the client app shows a QR but the admin Figma has no scan or "mark arrived" control; backend already has POST /admin/check-ins (added 2026-12-24)
- [ ] Local DB has the card migration applied as 0156 but dev renamed it 0154: fix before the next local `migrate.py up` (added 2026-12-24)
- [ ] Other Claude session: branch feature/reports-staff-rating must take origin/dev and drop its 0156 file; its uncommitted 0148-0155 collide with dev's numbers (added 2026-12-24)
- [ ] CI is ~13-22 min: plan pytest-xdist with a database per worker (new package, needs OK) and ask DevOps for `-n auto`; slow runner srv3 is 2.6x slower than github-runner-2 (added 2026-12-24)
- [ ] Decisions waiting on client/PM: no-show full-price switch, business-wide deposit number, close waitlist entry after two misses, public website waitlist join (added 2026-12-24)

- [ ] Reply to the client's question on second-business support and the setup checklist (added 2026-12-25) -> ~/Projects/Jolieden_Salon/Tasks/platform/open/2026-12-25-second-business-setup-scoping.md

## Bench

- [ ] Finish KB setup: use /log and /eod for one week (install.sh already run) (added 2026-12-20)
- [ ] Continue Valere COE_Tech docs one by one from VAL-COE-01: short summary of each, implement where needed (added 2026-12-20)
- Jolieden: commit the 2026-12-23 branch in separate commits (keep the waitlist session's files out), then match APIs to Figma; add tests for new report fields; ticket check on Monday first
