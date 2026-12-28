# Production after direction selection

## Write the engineering plan first

Use 07-production.md. Inspect workspace instructions, package manager, lockfile, routes, assets, environment examples, existing tests and current edits. Run baseline checks where feasible. Inventory existing routes from the router, build manifest, sitemap and supplied private list where authorized. Preserve conventions, existing URLs and working user changes. Capture baseline status and page identity for redesign comparison. Choose the smallest architecture that can support all requested behaviors. Static publishing can fit a brochure. Accounts, payments, inventory and private writes require explicit trust boundaries and valid integrations.

For every route and supported locale record its purpose, entry links, heading, primary destination, content source, states, smallest layout and acceptance IDs. Map a single scrolling page to sections and anchors. For a hybrid specify which content needs an independent URL. Track implementation as a table with ID, route, interaction, source of truth, failure mode, verification and status. Keep tests and evidence alongside their decisions.

Decide how content can be updated without editing animation logic. Define spacing, color roles, typography, motion tokens, layout constraints and focus rules. Identify shared elements and deliberate page-specific exceptions. Define asset sizes, data contracts, performance budgets, supported devices and test fixtures before choosing expensive effects.

## Execution order

1. **Signature slice.** Build the real content and final still frame in the actual stack. Add the useful action, small-screen version and reduced state. Then add the full choreography if applicable. Render it immediately. Verify the result at narrow and wide widths, test interruptions and check against the strongest reference. If it fails, revise the underlying idea before decorating secondary sections.
2. **Working spine.** Complete navigation, direct entry, primary flow and its result. Use real links, forms and controls. Confirm destination, history, refresh and return. Build the compact mobile version intentionally. Keep browser search, tab order, anchors and expected scrolling intact.
3. **Complete content.** Implement every requested section and route. Provide an answer and next step on each. Include genuine images or faithful original diagrams, captions, alt decisions and credits. Keep approved wording exact where required. Review every link, icon, footer, menu and boundary at realistic lengths.
4. **Interactions.** For each control specify idle, hover where applicable, focus-visible, active, selected, loading, disabled, empty, success, invalid and failure states where relevant. Provide cancellation and retry. Distinguish a temporary status from a persistent result. Test quick repeated activation and stale responses.
5. **Integration and recovery.** Wire requested services in the existing architecture. Keep secrets server-side. Validate inputs and permissions at the trusted boundary. Avoid duplicate writes and stale updates. Test with synthetic fixtures, authorized test endpoints and safe failure cases. Do not send real mail, charge a card or create public data merely to verify a path.
6. **Finish.** Set route-specific titles, language, helpful descriptions, useful sharing metadata and real canonical destinations when known. Check loading behavior, missing routes, layout shifts, font fallback, dark/light surfaces, empty queries and print if relevant. Remove temporary controls, placeholder links, unused dependencies and debugging artifacts created by this work.
7. **Local delivery.** Run available formatting, lint, types, unit, integration, end-to-end and production build checks. Inspect the production preview, not only the development server. Record exact commands, paths and known pre-existing failures in 07-build.md. Ship configuration examples with names only and explain genuine remaining setup. Deploy only where requested and authorized.

## Situations a polished hero can hide

| Flow | Positive proof | Failure rehearsal |
|---|---|---|
| Contact | Test receiver gets validated fields exactly once | Invalid email, timeout, duplicate action, retry without losing input |
| Booking | Correct time zone, party size and destination or sandbox confirmation | Closed hours, stale inventory, conflict, cancellation |
| Commerce | Variant, bag, subtotal and test payment agree | Stock change, rounding, unavailable variant, declined payment |
| Account | Correct role sees intended content after refresh | Expiry, revoked permission, sign-out and recovery |
| Search | Matching results, meaningful order and preserved query | No match, special characters, pagination and slow response |
| Media | Poster, controls, captions and meaningful alternative | Blocked playback, failed download and low bandwidth |
| Dashboard | Data source, scope, date and units are clear | Empty, stale, partial and failed data remain distinguishable |

Use only rows relevant to the request. An unconfigured endpoint is a real limitation. When blocked, deliver the functioning authorized portion with a truthful status. Never return a fake success to make a test appear green.
