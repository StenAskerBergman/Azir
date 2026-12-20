# Quarior integration source inventory

HEAD `08dc982dec0fa8cfa2715316b6e95ac7fd67ffb8`; proposed descriptor SHA-256 `b75667497b99dc31bcc397fb8593c5f0c658c573c943a29200a58c0c0f9bd63f`. Run `python -B diagnostics/commit-review/integration-closure-scan.py` in the local checkout to regenerate from the installed layers.

Counts: head_override 299, head_identical 1746, fallback_identical 113, unresolved 3. Quarior editor/source-only files excluded: 7. The JSON lists every included source path, its hashes, HEAD blob or unmasked same-path fallback.

Three missing paths are accounted for by merges: the French source has 2 identical keys at its corrected location; both Demacia faction IDs exist in the merged HEAD file; all 11 occupation IDs exist, with 9 normalized bodies matching and 2 differing. These checks do not prove semantic equivalence or runtime behavior.

Replacement masking is considered for physical fallback. This inventory does not simulate the engine, validate dynamic paths, archives, dependency versions, multiplayer or visuals. HEAD overrides are Azir paths and are not claimed identical to Quarior or to any earlier live checkout. Recheck the descriptor hash after concurrent edits.
