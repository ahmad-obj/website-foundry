# Motion direction and observation

## Intensity contract

| Mode | Signature | Supporting feedback | Unacceptable default |
|---|---|---|---|
| Quiet | A useful visual correspondence, labeled comparison, or immediate change on selection. With zero motion requested keep it static. | Visible focus, active state and placement. Optional short color changes only if welcome. | Entrance gates, forced pins, drifting art, animated body copy |
| Balanced | One explanatory change that preserves context, such as an item moving into its summary | Short state changes, meaningful hover or focus, native scroll by default | Repeated scene transitions or an intro before the task |
| Expressive | A deliberately staged sequence with a single cause, rising tension, a decisive change and a readable ending | Rhythm through variations in scale, pace and stillness, with quick controls | Several unrelated spectacles competing for attention |

Intensity is distinct from reduced motion. Every mode needs a version that keeps all information and tasks without nonessential movement. User preference for no motion applies even if the OS has no preference.

## Define the signature in frames

For the chosen object or idea write the initial state, trigger, response, consequence, reading hold, end state, interruption, reverse path and fallback. Mark the viewer's focus at 0, 25, 50, 75 and 100 percent. Separate scroll distance from elapsed time. A visitor can park at any progress value. Check that context survives every pause. A pinned stage must release reliably in both directions and offer a direct route to essential information.

Example study for a repairable lamp, assuming accurate component drawings. At 0 the whole lamp and repair action are visible. At 25 the shade clears the socket. At 50 the retaining ring and its matching groove align on a ruled axis. At 75 the part number appears beside the ring. At 100 the labelled exploded view and parts link remain. On phones use a vertical diagram and step buttons. In quiet or reduced mode show the complete diagram and keyed parts list. Without verified internals, show documented external adjustments instead.

## Motion recipes to adapt

| Mechanism | Starting behavior | Test or fallback |
|---|---|---|
| Selection follows result | Keep the control still. Show an outline immediately, move the corresponding marker 160–240ms, then refresh the detail. | Rapid changes resolve to the latest choice. Announce final state once. |
| Shared object to detail | Match bounding boxes between views. Carry the same crop 350–600ms and settle the caption after arrival. | Direct URLs, back and focus still work without the transition. |
| Material response | A small anticipation precedes a heavy turn. Spend most time on travel and allow a short settle. | Avoid bounce on precision controls. Keep a static view. |
| Drawing teaches order | Reveal a single path from source to destination, highlight the receiving point, hold labels. | A numbered diagram communicates the same order. |
| Product proof | Begin on an intelligible input. Demonstrate one edit and immediately expose its actual effect. | A labeled example must never pretend to be a running service. |
| Before and after | Match the common feature spatially. Advance a divider or toggle around that fixed reference. | Provide buttons or keys in addition to dragging. |
| Index preview | Change the associated image after a short hover dwell. Cancel stale loads and retain the active row. | Focus and touch reveal the same information. One tap can still open the item. |
| Chapter handover | Let a shared line, crop or axis continue across the break. A hard cut works where the message changes. | Preserve heading order and avoid empty space on unpin. |
| Variable type | Change width or weight on one meaningful word within reserved bounds. | Confirm the real font axis and absence of layout shifts. Never split readable paragraphs. |
| Menu expansion | Anchor expansion at its trigger, establish the close control first and move focus appropriately. | Escape, outside dismissal where safe, scroll restoration and return focus. |
| Form feedback | Mark the affected field locally. Keep entered data and link the error to its label. | Use text and state, never shake alone. |
| Material or lighting change | Change the light or surface only when it reveals a property. Keep viewpoint stable. | Supply stills that reveal the same feature without a graphics context. |

## Timing and engineering

These are starting points for original decisions. Never report them as observed timings. Direct feedback should begin promptly. Try 100–180ms for small state changes, 200–420ms for local panels and 500–900ms for substantial scene moves. Increase with distance and perceived weight. An ease-out such as (0.22, 1, 0.36, 1) gives quick acknowledgement. Controlled travel might use (0.65, 0, 0.35, 1). A scrubbed position may map directly to progress. Avoid easing a position twice. Stagger only where it explains order, with total delay bounded even for long lists.

Prefer CSS for simple states, native scrolling for navigation, and one existing animation system for coordinated timelines. For GSAP align named beats, rebuild breakpoint-specific scenes on changes, refresh geometry after assets settle and dispose listeners, pins and timelines on navigation. Avoid scroll smoothing when it compromises wheel, touch, keyboard, anchors or page search. Use time-based values, batch reads and writes, and avoid animating layout or large blurred layers per frame.

Make the static document usable before enhancement. Respect changes to reduced motion during a session. Remove displacement, zoom, auto-advance, scrub spacers and inertia, stop decorative loops, and set a meaningful result immediately. Keep native focus, text and actions. Provide pause controls for ongoing motion, avoid flashing, stop media offscreen and on hidden tabs. No mandatory wait for a loader. An optional intro needs explicit support in the brief, fast skip, a visible first frame and a usable failure path.

Test the motion with slow scroll, fast fling, reversal, reload halfway, repeated input, resized viewport, browser back and interrupted network. Compare the actual rendered rhythm with the storyboard, especially the pauses. If motion fails to explain or delight in a way specific to the subject, remove or replace it.
