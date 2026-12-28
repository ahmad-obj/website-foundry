# Motion direction and working examples

Run the [ink studies](../assets/motion/index.html) through a local static server, for example from the skill directory run `python3 -m http.server 4187 --bind 127.0.0.1 --directory assets/motion`. Open http://127.0.0.1:4187/. Inspect [motion.js](../assets/motion/motion.js) and [motion.css](../assets/motion/motion.css). Copy just the relevant behavior and style into the project. Replace the art and timing. The sample demonstrates mechanics. Its controls expose states for experimentation. Leave those controls in the lab unless the visitor needs them. Avoid repeating its visual theme.

## Choose the driver

- An editorial detail coming into view uses data-reveal on nonessential art. IntersectionObserver plays a short crop once. Leave headings, controls and body visible immediately. If it feels like every section announces itself, remove all but the narrative turn.
- A meaningful spatial transformation uses data-track around one data-scene. The scroll travel equals track height minus viewport. Map the first and last tenth to a held pose. Attach data-plate and data-proof to separate real layers. Keep sticky ancestors free of scrolling overflow. Check the whole scene fits before pinning. Short screens and reduced motion see the separated pose in flow. Place required text and actions outside the track. A decorative pan does not justify a pin.
- A physical act uses data-press in data-impression. Match contact to the tangible surface. The example delays ink until impact, then releases with a different ease. Keep the accessible toggle label stable. Transfer an imprint, fold a seam or expose a real layer. Commit application state independently of visual timing.
- A direct comparison uses a native 0–100 range with data-split and a clipped data-after inside data-comparison. Align the two subjects before animating. No easing between finger and result. Test keys, pinch zoom, endpoints and vertical scroll. Supply text explaining what changes.
- For route continuity, include the CSS on both documents for same-origin transitions. Preserve normal navigation. For a client router wrap only its ready DOM update in changeView. Keep focus, title, back behavior and scroll restoration under router control. Name one shared element with a unique view-transition-name on each side. If a grid has repeated items, name only the selected one and clear it on return. Never wait for an exit animation to begin fetching.

## Choreograph the seam

Storyboard outgoing object, retained anchor, incoming detail. Try a match cut on the silhouette, a shift from macro image to annotated specimen, or a rule extending from a chart into a table header. Hold the anchor still for the swap. Start reading once motion leaves the text area. When two panels have unrelated jobs, a clean change of density can carry the handover. Avoid gratuitous wipes, scroll hijacking and permanent cursor lag.

Quick control feedback starts immediately and settles around 120–200 ms. An explanatory move can use 300–550 ms. A larger transformation can span a viewport of intentional travel. Choose scale from the physical action and available space. Use a fast approach with a sharp stop for a latch, a longer deceleration for a heavy drawer, direct linear displacement for dragging. A second object may follow by a few frames if it is physically affected. Avoid staggered waiting for interactive controls.

## Implementation choices

Native CSS covers most feedback. Use the Web Animations API for a reversible timed effect, or the project's existing GSAP timelines for precise multi-object coordination. Keep GSAP optional. Use one progress driver per property. Remove listeners, observers, pinning and inline transforms on unmount or preference change. Do not run simultaneous animation libraries for the same beat. Limit full-screen filters and offscreen rendering. Check image decoding, layout shifts and responsiveness under CPU slowdown before judging smoothness.

Inspect quarter positions slowly, then at natural speed. Try opening at a deep link, tabbing past a scene, moving backwards, interrupting a transition and changing reduced motion while pinned. Verify no hidden information, stranded spacer, clipped button, focus loss or duplicate route commit. A one-frame screenshot cannot establish smoothness.
