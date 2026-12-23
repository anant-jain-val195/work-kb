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

## Bench

- [ ] Finish KB setup: use /log and /eod for one week (install.sh already run) (added 2026-12-20)
- [ ] Continue Valere COE_Tech docs one by one from VAL-COE-01: short summary of each, implement where needed (added 2026-12-20)
- Jolieden: commit the 2026-12-23 branch in separate commits (keep the waitlist session's files out), then match APIs to Figma; add tests for new report fields; ticket check on Monday first
