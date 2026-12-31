# Open tasks

Personal and cross-project to-dos. Monday tickets and project plans are tracked in their own places (see README.md).
Format: `- [ ] <task> [<ticket>] (due YYYY-MM-DD) (added YYYY-MM-DD) -> <plan link>`

## Jolieden Salon

Live plan status: `~/Projects/Jolieden_Salon/Tasks/README.md` ("Open now").

- [ ] Tell the security team: the Valere global Git hook runs a repo's own script on `git clone` (confirmed with a harmless test 2026-12-30), so cloning an untrusted repo can run code; also the commit scan fails on old false positives in the whole folder (added 2026-12-30)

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

- [ ] Send PM the verified Kiosk Figma answers (client questions on add-ons, reception reset, request buttons/language, phone masking; design fixes on tip, custom tip, tax, error screens) (added 2026-12-25)
- [ ] Kiosk: approve the API plan (D3 agreed; D1, D2 and the QR payment page open) and send the 20 client questions (they replace the 25 Dec list) (added 2026-12-27) -> ~/Projects/Jolieden_Salon/Tasks/kiosk/open/2026-12-27-kiosk-app-apis-plan.md
- [ ] Floor Map backend is committed on local `feature/floor-map` (not pushed): review, merge `dev`, push, open the PR to `dev`, confirm the defaults with the client [13891369926, 13891396960, 13891369328, 13891369281, 13891396926, 13891397026] (added 2026-12-30) -> ~/Projects/Jolieden_Salon/Tasks/admin-web/open/2026-12-30-floor-map.md
- [ ] Floor management comes before the kiosk: send PM the final list of 2026-12-30 (6 new BE tickets, update 13876612903, FE tickets for the new screens; replaces the 2026-12-28 drafts), send the designer the 14 screens, then put the IDs in section 9 of the kiosk plan (added 2026-12-28) -> ~/Projects/Jolieden_Salon/Tasks/kiosk/open/2026-12-27-kiosk-app-apis-plan.md
- [ ] Admin Roles: the client's document lets an owner edit every group except Admin, but our built-in roles (Front Desk, Manager...) can't be edited per organization, only copied to a custom role; plan it in the admin session (added 2026-12-27) -> ~/Projects/Jolieden_Salon/Docs/Roles-and-Permissions.pdf
- [ ] Bug on dev: changing the tip or discount after a checkout payment/QR has started still charges the old amount; fix planned in the kiosk plan CP6, tell the admin session (added 2026-12-27) -> ~/Projects/Jolieden_Salon/Tasks/kiosk/open/2026-12-27-kiosk-app-apis-plan.md
- [ ] Reports backend fixes found while writing the frontend guide: (1) Sales, Daily Summary, Payroll, Net Revenue and the payments date filter cut days in UTC, not salon time; (2) return rates are always 0 on Day/Week, the Figma shows a value, needs a rule; (3) avatar_url returns raw s3: keys (added 2026-12-29) -> ~/Projects/Jolieden_Salon/Tasks/admin-web/docs/23-reports-complete-integration.md (section 11.1)
- [ ] Ask the designer about Reports: Forecast frame repeats Clients blocks, Month/Year chart grouping, forecast range on Saturday, week starts Sunday or Monday, "50% fee policy" text (added 2026-12-29)
- [x] Register: cash checkouts and cash refunds reach the cash drawer automatically [13729012281] (added 2026-12-29) (done 2026-12-30, not on dev yet)
- [x] Co-stylist: removing an assistant gives the commission share back to the primary stylist [13729012278] (added 2026-12-29) (done 2026-12-30, not on dev yet)
- [ ] Get PR #139 (all five tickets, to `dev`) reviewed and merged, then ask PM to move the tickets to Dev Done [13729012281, 13851360015, 13729012278] (added 2026-12-30) -> ~/Projects/Jolieden_Salon/Tasks/admin-web/open/2026-12-29-finish-sprint6-tickets.md
- [ ] After the merge: pay one waitlist deposit link with a Stripe test card on dev, and check PUBLIC_WEB_BASE_URL is set there so the client returns to the offer page [13851360015] (added 2026-12-30)
- [ ] A cancelled booking's cash deposit refund stays pending for ever: the desk needs a way to mark it handed back (added 2026-12-29)

## Bench

- [ ] Finish KB setup: use /log and /eod for one week (install.sh already run) (added 2026-12-20)
- [ ] Continue Valere COE_Tech docs one by one from VAL-COE-01: short summary of each, implement where needed (added 2026-12-20)
- Jolieden: commit the 2026-12-23 branch in separate commits (keep the waitlist session's files out), then match APIs to Figma; add tests for new report fields; ticket check on Monday first
