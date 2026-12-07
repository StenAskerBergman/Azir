# Reviewing a research sequence

Edit [Sequence.json](Sequence.json) to record the author's choices. [Review.md](Review.md) and [Icon briefs.json](<Icon briefs.json>) are generated. Keep decisions in the manifest so reruns preserve them. The [older design notes](../README.md#infantry-training-adaptation-decisions) record earlier passes.

Use the [research line goals](<../Research Line Goals.md>) to pick one complete sequence and agree on its purpose in 990 before reviewing individual nodes.

Run from the Azir checkout with Python and Pillow installed. This pilot uses the frozen OWB baseline configured in `tools/import_owb_tech_levels.py`.

```powershell
$sequence = 'documentation/research-design-reference/infantry-training/Sequence.json'
python -B tools/research_adaptation.py $sequence review-text
```

For another sequence, put a manifest in its own directory. Point it at one live technology file, the corresponding frozen OWB file, and their English localisation and sprite registries. List the complete sequence in display order. Use `complete_row` where the sequence occupies an entire named row. Use `reference_id` where a live technology ID differs from the original. The report shows local script references, gates and direct unlocks. Scripted effects still need source review for indirect rewards, dependency mods and grant conditions.

Use the [Text Review](<Text Review.md>) while confirming the names, descriptions and effects. The three-column output leaves out deferred tiers. Run `review` separately for the full source trace.

## Original art

Start this stage once the research text is confirmed. Use the [saved art-brief fields](<../Research Line Goals.md#later-art-pass>) and make icons in series. The full review writes prompts for nodes awaiting art. Generate an original transparent PNG from its prompt using ImageGen. Then run the command below. The tool archives the PNG and the prompt, checks the frozen reference for a direct copy, and builds the native-size preview from the current sprite dimensions. Set `--prompt` if the prompt differs from the generated brief. Drafts stay beside the manifest for review.

```powershell
python -B tools/research_adaptation.py $sequence prepare-icon unit_training_tech_1 'path/to/original.png' --origin 'OpenAI built-in ImageGen'
python -B tools/research_adaptation.py $sequence review
```

## Apply an approved tier

Once the author has approved every title, description and icon in the tier, set the title and description status to `author-approved`. Generate the review again and record its tier fingerprint under `approved_tiers` in the manifest. The fingerprint covers the reviewed text, mechanics and art. Recheck approval if any of these change.

```powershell
python -B tools/research_adaptation.py $sequence apply Basic
python -B tools/research_adaptation.py $sequence apply Basic --write
```

The first command checks readiness. The second updates only that tier's titles, descriptions and sprite paths and installs its original textures at new paths. Technology definitions, shared OWB textures and other tiers keep their existing bytes. Apply expects a unique existing localisation key and medium sprite binding for every node. The pilot has no approved tier fingerprint. The new Advanced nodes and their links require a separate implementation once the gains and access route are decided.
