# Combining a direction

In settings.json use a [genre slug](genres.md), pages equal to single or multi (hybrid uses multi), motion equal to quiet, balanced or expressive, and an integer seed. Use only available asset classes and explicitly justified capabilities. Example for a photo-led two-route portfolio with no intro:

```json
{
  "genre": "portfolio",
  "goal": "explore",
  "motion": "expressive",
  "pages": "multi",
  "assets": ["photos", "variable"],
  "prefer": ["layout.one-ratio", "signature.object-per-item"],
  "exclude": ["scroll.infinite-field"],
  "seed": 37,
  "apple": false,
  "heritage": false
}
```

- Set goal to the closest confirmed visitor action from [goals.json](goals.json) or leave it null when none fits. Choose book, buy, inquire, learn, try, compare, explore, read, operate, attend or support. This biases choices toward useful mechanisms within a genre. For example, a restaurant selling pantry products and one taking bookings should have different first decisions. It does not add functions to the requested scope.
- photos, video and model mean real usable material or a credible authorized way of producing it. ui means a faithful interface can be shown. code means a real command or editor demonstration makes sense. data means evidenced or explicitly labeled example data. variable means the required variable font is available.
- intro permits consideration of an optional expressive intro. search means a working search function belongs in scope. Leave both out unless warranted. Only enable apple for an explicit Apple-style request and heritage for an appropriate type direction. These are creative options, never permission to copy marks or fonts.
- prefer gives a soft bonus. exclude is a hard veto. Both take full IDs from the JSON files in references/bank. Use the same spelling as the files. If new information changes settings, revisit knowledge and dependent decisions.
- When ideation is complete, use run.py pick and describe. Pick writes a new 05-options.json and refuses to overwrite an existing one. To repeat after a change preserve previous options under a different filename and regenerate. Describe prints the actual summaries, recipes and token suggestions. Check inherited recipe numbers against the current stack and observations.
- The 19 slots are layout, hero, voice, frame, nav, palette, type, imagery, signature, footer, hover, heading, scroll, pattern, transition, cursor, move, colour and loader. The first term of each ID names its slot. Inspect only the relevant files when refining a choice. Palette holds token suggestions, colour describes their role.
- The engine filters incompatible candidates, evaluates partial combinations in a bounded search, rewards affinities and supported pairings, and penalizes recent and within-round reuse. It seeks three alternatives. A seed and identical history reproduce the draw. It cannot read a design brief, inspect rights or measure beauty. Its ranking proposes ingredients only.
- The 26 genre profiles add task-specific layout choices to the original families. When no catalogue asset is available, explore typography, an original diagram or a useful control. A slot can represent a still or ordinary behavior. A quiet signature never requires animation even if a surrounding data entry describes one.
- Map each concept to the closest option. Check for semantic clashes the catalogue cannot detect, such as a physical metaphor that misrepresents how the product works. If suggestions converge, keep three distinct authored concepts. A manual combination may reuse parts across options. Do not sacrifice the brief to broaden the search. With impossible constraints, identify the conflict and author manually, documenting any unavailable automatic check.
- Put one complete 19-key object in selected.json matching the winning treatment. Use the nearest valid structural analogue for original work and document differences in 06-direction.md and 10-decisions.md, including any unimplemented effects. At handoff record only actual treatments in [built.json](proof.md). Never claim an invented technique was observed on a source site.

For a standalone check, use the actual settings as flags, including exclusions and opt-ins. The direction checkpoint already applies these from settings.json.

```sh
python3 -B "$S/scripts/combine.py" check portfolio --goal explore --motion expressive --pages multi --assets photos variable --exclude scroll.infinite-field --choices "$R/selected.json"
```

The bank includes 176 adapted active entries from the MIT-licensed DopeDesign catalogue plus original additions. [Original notice](../LICENSE.dopedesign). Every entry is an optional idea. The current brief, real capabilities and accessibility govern its use.
