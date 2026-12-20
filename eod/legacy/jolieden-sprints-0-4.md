# Jolieden Salon EOD history, Sprints 0-4 (Aug 24 - Sep 25, 2026)

Imported 2026-12-20 from `~/Projects/Jolieden_Salon/Stories and EOD/EOD Tracker.xlsx` (sheet "EOD Log"),
which is now archived. One block per board story. Hours = Estimated SP x 8. Story-level only, not per day.
Nothing was recorded in the tracker after Sprint 4 (Sep 25). Days after that are rebuilt on request from git,
the `Tasks/` plans and Monday.

## Sprint 0

### BE - Core Database Schema Design & Migrations [12878045214]
- Timeline: Aug 24-25 | Type: Feature | SP: 1 (8h) | Status: Submitted
- Designed the core data model (clients, stylists, stations, appointments, services, inventory) with migration scripts; first migration creates all core tables with correct relationships and constraints; seed/fixture script populates representative test data for local development.

### BE - API Project Scaffolding & Base Middleware [12878081016]
- Timeline: Aug 25 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Set up the API project structure, routing, and base middleware (validation, error handling, logging); every request passes through validation/error-handling consistently and is logged with a request ID for traceability.

### BE - JWT Token Validation & Role Resolution [12878081650]
- Timeline: Aug 25-26 | Type: Feature | SP: 0.5 (4h) | Status: Submitted
- Built token validation resolving the caller's identity and role (Client, Stylist, Receptionist, Manager, Owner), attached to the request context; an invalid or expired token is rejected with 401. (Board text named Cognito; built against phone+OTP + custom JWT per the client's 14 Aug reversal, not Cognito - same AC, different provider.)

### BE - Stripe SDK Integration (Backend Code) [12878093968]
- Timeline: Aug 26-27 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Integrated the Stripe SDK with a service wrapper for payment intents and webhooks; a payment intent's response is normalized into the app's internal payment model; every webhook's signature is verified before processing.

### BE - Twilio SDK Integration (Backend Code) [12878087470]
- Timeline: Aug 27 | Type: Feature | SP: 0.5 (4h) | Status: Submitted
- Integrated the Twilio Conversations SDK with a service wrapper for sending/receiving SMS; an inbound webhook is signature-verified then parsed and handed to the conversation handler; outbound delivery status is tracked. (Real end-to-end sending to arbitrary numbers stays gated on the client's A2P 10DLC registration - the dev-code wrapper itself is done.)

### BE - Shared Availability Service (Foundation) [12878122718]
- Timeline: Aug 27 | Type: Feature | SP: 0.5 (4h) | Status: Submitted
- Built the shared availability-checking service every booking surface calls, so website/app/AI Concierge never show conflicting slots; a slot query returns only genuinely open slots; a database-level constraint prevents two simultaneous bookings for the same slot from both succeeding.

## Sprint 1

### BE - Stripe Webhook Idempotency Ordering [12944411092]
- Timeline: Aug 31 | Type: Feature | SP: 0.5 (4h) | Status: Submitted
- Fixed the ordering bug where a handler crash after the idempotency commit stranded a paid deposit; the handler now runs before the event is marked processed, so Stripe keeps retrying until it succeeds. Confirmed the Twilio webhook path unaffected; added regression tests.

### BE - Surface Separation on Login (OTP + JWT aud claim) [12944411622]
- Timeline: Aug 31 - Sep 1 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Every login now carries which app surface it came from (client app / admin web / public site); rejected with 403 wrong_surface unless the caller holds a role in that tier. Surface is stamped as the JWT aud claim and stored on the session, re-checked on every refresh. Kiosk-tier roles blocked from phone+OTP login entirely (migration 0036).

### BE - Offboarding / Account Disable Fix [12944422496]
- Timeline: Sep 1 | Type: Feature | SP: 0.5 (4h) | Status: Submitted
- Added a durable disable flag (migration 0037) checked before roles resolve on login/refresh; disabling a user revokes every session for them across every org immediately. Ops script to disable a user, revoke sessions and write the audit rows.

### BE - Auth-Event Audit Logging [12944433192]
- Timeline: Sep 1-2 | Type: Feature | SP: 0.5 (4h) | Status: Submitted
- Every login/refresh/logout (success or failure) now writes one audit_log row - identifiers only, never the phone number - best-effort so a logging failure can't break authentication. Real client IP resolved behind the configured proxy-hop count.

### BE - Tenant Settings & Feature-Toggle Service [12944438491]
- Timeline: Sep 2 | Type: Feature | SP: 0.5 (4h) | Status: Submitted
- Built the settings read/write service: one composed read model (branding + booking policy + every feature flag resolved to its default when unset); field-by-field audit on write. Added require_feature() route guard; multi-location aware.

### BE - Pricing & Catalog Reads (Base Pricing Only) [12944422918]
- Timeline: Sep 2-3 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Built the shared pricing resolver (base + modifiers + add-ons minus discounts, integer cents, validated against the service's own location/modifier groups) and read-only catalog endpoints (services, add-ons, looks, stylists) - deactivated items never appear.

### BE - PIN Step-Up & Kiosk Device Tokens [12944438997]
- Timeline: Sep 3-4 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Built staff PIN verification (HMAC-hashed, trivial-run denylist, 3-strike lockout, every attempt logged) and kiosk device session tokens (station+appointment scoped, one live session per station, cross-station requests rejected and audited).

### BE - Appointment Status State Machine [12944403970]
- Timeline: Sep 4 | Type: Feature | SP: 0.5 (4h) | Status: Submitted
- Built the one validated place that moves an appointment between statuses (migration 0038): rejects any transition outside the 9-state graph with 409, stamps the right timestamp column, writes one history row per real move. Deposit webhook migrated onto it.

## Sprint 2

### BE - Notification Delivery Retry & Failure Flagging [12988740347]
- Timeline: Sep 7 | Type: Feature | SP: 1 (8h) | Status: Submitted
- Reworked the notification worker to retry failed SMS/email with backoff (1m/5m/30m, configurable cap); added an attempt counter + failed_permanent status; hard failures (bad number, unsubscribed) skip retry and flag for the admin view; send functions return a result object instead of swallowing errors into a string.

### BE - Email Channel Live + SMS [12988745367]
- Timeline: Sep 8 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Added STOP-to-email routing with the channel switch recorded; a failed_permanent SMS with an email on file gets one deduped fallback email; both-channel opt-out records skipped_consent; new automated_email consent type; built the email templates.

### BE Notification Consolidation Window [12988757351]
- Timeline: Sep 8-9 | Type: Feature | SP: 1 (8h) | Status: Submitted
- Changed the flow to queue-wait-send (120s window via dedup_key); repeated edits to one appointment fold into the same queued row; the delayed send re-reads current appointment state; a sending status closes the race so a late edit starts a fresh notification instead of being absorbed.

### BE - Per-Permission Realtime Channel Authorization [12988757355]
- Timeline: Sep 9-10 | Type: Security | SP: 0.75 (6h) | Status: Submitted
- Added a channel-to-permission map so realtime subscribe checks the same permission the matching HTTP route checks; gave the gateway its own DB connection (had none before); added the floor.view permission; registered two channels that were being published to but never listed.

### BE -Realtime Connection Re-Auth & Reconnect Resync [12988730009]
- Timeline: Sep 10-11 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Added a 60-second re-auth loop on live sockets (token expiry/rotation + permission re-check, drops on failure); a hard 15-minute connection cap forcing reconnect with a fresh token; one state-snapshot frame per subscribe before any live deltas.

### BE - Outbound Notification Delivery Log Endpoint [12988789343]
- Timeline: Sep 11 | Type: Feature | SP: 0.5 (4h) | Status: Submitted
- Built GET /api/v1/admin/notifications - keyset pagination, org-scoped via RLS, gated on reports.view + admin_web; failed_permanent rows return the failure reason and attempt count.

### BE - Templated Notification Content with Merge Fields [12988768542]
- Timeline: Sep 11-12 | Type: Feature | SP: 0.5 (4h) | Status: Submitted
- Built a template registry with full merge fields (client, service, stylist, date/time, location); added the stylist join; a graceful-degrade guard for a missing field; moved receipt rendering onto the same system.

## Sprint 3

### BE - Owner Pricing Write API [13037309452]
- Timeline: Sep 14 | Type: Feature | SP: 0.4 (3.2h) | Status: Submitted
- Built PUT /api/v1/admin/pricing so the owner can edit service base price, fees, duration and buffers; validated and audit-logged. Added modifier-group/option/add-on/discount CRUD under the same endpoint. New catalog.manage permission gates it.

### BE - Service Price Versioning [13037306117]
- Timeline: Sep 14 | Type: Feature | SP: 0.4 (3.2h) | Status: Submitted
- Built pricing-rule versioning: every price change writes an immutable service_price_versions snapshot with an effective_from timestamp, written from the same transaction as the pricing write. Confirmed old appointments still show the price that applied when they were booked.

### BE - Settings Change Realtime Propagation [13037290534]
- Timeline: Sep 15 | Type: Feature | SP: 0.25 (2h) | Status: Submitted
- Wired settings changes onto the realtime settings channel - a change now publishes a snapshot scoped to that organization, and a reconnecting client gets the current state before any deltas.

### BE - Twilio Delivery Status Callback [13037309692]
- Timeline: Sep 15 | Type: Feature | SP: 0.25 (2h) | Status: Submitted
- Wired up Twilio's delivery-status callback so an outbound SMS row shows whether the message actually landed. A reported hard failure is treated the same as the existing failed_permanent path.

### BE -Redis API Rate Limiter [13037303074]
- Timeline: Sep 15 | Type: Security | SP: 0.5 (4h) | Status: Submitted
- Built a Redis-backed rate limiter for the API plus a small CacheClient seam. A client that exceeds the configured limit gets 429 until the window resets; if Redis itself is unreachable requests still go through (fail-open) rather than the API going down with it.

### BE - Push Notification Channel [13037288134]
- Timeline: Sep 16 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Built the push notification channel: a new device_tokens table, register/unregister endpoints, and the Firebase adapter. Degrades cleanly to skipped_unconfigured when Firebase creds aren't set, same pattern email already had for Postmark.

### BE - Instant Session Revocation (Sub-TTL) [13037299183]
- Timeline: Sep 14-17 | Type: Security | SP: 0.5 (4h) | Status: Submitted
- Added a session-id claim to the access token so a revoked session stops working immediately instead of waiting out its own expiry. A token issued before this change with no sid claim is still honoured until its natural expiry, so nothing broke retroactively.

### BE - Chair Check-In & Floor State Machine [13037303147]
- Timeline: Sep 14-18 | Type: Feature | SP: 1.25 (10h) | Status: Submitted
- Built the floor-ops check-in flow driving real chair state (migration 0006 station_states, MOD02-F01/MOD06-F01). check_in_appointment moves the appointment status and the chair state together in one transaction, driven from the kiosk activation flow, and pushes the change on the realtime floor channel. A manager override path is logged; an idle kiosk session gets swept clear instead of leaving the chair stuck. Confirmed complete and shipped ahead of the board's Sep 18 timeline.

### BE - Assistance Request Queue [13037313321]
- Timeline: Sep 18 | Type: Feature | SP: 1 (8h) | Status: Submitted
- Built the assistance-request queue (MOD02-F02/MOD06-F02). Request types and their cooldown/escalation durations are data-driven (assistance_request_types), not hardcoded, so adding a new button is a data change, not a code change. A repeat request while one is still open returns the same row instead of duplicating; a DB unique constraint (migration 0063) is the real enforcement under a race, with the resolve-anchored cooldown clearing early on staff resolution. Confirmed complete and shipped ahead of the board's Sep 18 timeline.

### BE - V1 AC & Feature Priority Audit
- Timeline: Sep 17 | Type: Admin | SP: 0.25 (2h) | Status: Submitted
- Read the full V1 User Stories & Acceptance Criteria doc, the Feature Prioritization Plan, and the Software Requirements Document, and checked all 34 V1 features against what's actually built. Gave each feature a verdict (built, partial, not built) with the endpoint or file that proves it. Found 4 real gaps the acceptance criteria call for. Also reconciled the demo-app gap list from earlier in the week: some items are real V1 requirements, some are already V2, some aren't in the spec at all. Wrote it all up as a checklist doc.

### BE - V1 Gap Closure (reward tiers, client check-in, catalog filters, Employee of the Month)
- Timeline: Sep 17 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Added a client check-in endpoint reusing the existing appointment status flow. Built free reward tiers for loyalty with point thresholds (migration 0074), separate from the existing paid membership tiers; the loyalty screen now lists every tier, marks which are unlocked, and says how many points are left to the next one, plus admin endpoints to manage them. Added duration and hair-length filters to the catalog (length matches the Waist/Butt/Knee modifier options, the only length data the spec defines). Made Employee of the Month show up on the client home screen, the stylist's own profile, and the kiosk, with a live update on confirmation instead of sitting in the admin table only. Wrote 41 new tests and ran the full suite to confirm nothing broke. Split into 3 commits.

## Sprint 4

### BE - Service Progress Phase Controller [13067791475]
- Timeline: Sep 18 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- 5-phase service-progress controller (prep through finish) replacing the single in-progress flag. Pause/resume update the state and remaining-time estimate; a skipped or overridden phase is flagged for review, not silently allowed. Feeds the same realtime channel as the chair state machine.

### BE - QC Photo Capture & PIN Override [13067794384]
- Timeline: Sep 18 - 21 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Required QC photos captured per service; a service can't be marked done with a missing required photo. A manager PIN override unblocks it and logs against their PIN. A photo needing removal is soft-deleted, never hard-deleted. Reuses the qc_override PIN context seeded back in Sprint 1, which had no caller until now.

### BE- Stylist Prep Workspace [13067794388]
- Timeline: Sep 21 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- One screen for a stylist's upcoming client details and starting the service. Only their own or co-assigned appointments ever show. Starting the service transitions the appointment status and the chair state together.

### BE - QC Braid Spec Authoring & Versioning [13078130380]
- Timeline: Sep 21 - 22 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Stylists and managers can author and version braid style specs. Saving records a new version with who/when; the prior version stays retrievable. The current version shows by default, with history on request.

### BE - Kiosk Feature-Toggle Enforcement [13078125610]
- Timeline: Sep 22 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- The existing kiosk feature flags now actually gate behaviour instead of being ignored. A salon with a flag off gets the feature rejected at the kiosk; on, it behaves normally.

### BE - Client Journey Photo Gallery [13078130653]
- Timeline: Sep 22 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- The client's hair-journey timeline shows real QC photos once they exist, via short-lived signed URLs. Another client requesting someone else's photos gets a 404.

### BE - Floor Ops Production-Readiness Pass [13078128462]
- Timeline: Sep 22 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Load test confirmed at 30 chairs / 30 stylists - the floor-map read stays index-backed, well under the 3s target. Security re-check found and fixed real issues: a permission-check bypass on assistance-request assignment (read permissions directly instead of the shared resolver, so a per-user revoke was ignored), and a revoked session that could still open a new realtime socket for up to 60s before the next re-auth check caught it.

### BE - Client Home Screen API [13078114775]
- Timeline: Sep 23 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- One endpoint for the client app's home screen instead of three separate calls - greeting, membership tier, next appointment. Reads from the same tables the admin calendar already reads, no separate cache.

### BE - Client Loyalty Balance & Ledger [13078153704]
- Timeline: Sep 23 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Client-facing read of the points balance and history. The balance matches the ledger exactly and pending points are excluded. An entry about to expire shows its expiry date.

### BE - Client Wishlist API [13078172604]
- Timeline: Sep 23 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Clients can save, list and remove looks they like. Saving the same look twice doesn't duplicate it. A look later deactivated by the salon still shows in the wishlist, flagged unavailable.

### BE - Client Hair Journey Timeline [13078175913]
- Timeline: Sep 24 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Client-facing timeline of completed appointments. Only completed ones show, not cancelled. An appointment with two stylists credits both. Rebooking from history prices at today's rate, not the frozen historical one.

### BE - In-Chair Feedback Capture [13078176202]
- Timeline: Sep 24 - 25 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- A client can rate their service from the kiosk right after checkout. A 1-3 star rating auto-flags for manager attention. A second submission for the same appointment is rejected. Appointment id comes from the verified kiosk session token, never a client-supplied field.

### BE - Admin Feedback Review & Resolve [13078189498]
- Timeline: Sep 25 | Type: Feature | SP: 0.75 (6h) | Status: Submitted
- Managers can see and resolve flagged feedback. A stylist-role user reading the feedback list gets 403, even for their own appointments. Resolving records who and when.

Total: 45 stories, 240.4 hours.
