"""Compare scanned scripted recruits with catalog IDs, without inferring scope."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
PREFIX = 'Runeterra Character Catalog - '
REPORT = DOC / (PREFIX + 'scripted recruitment review.md')
RUNETERRA = Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701')
QUARIOR = Path('E:/SteamLibrary/steamapps/workshop/content/394360/3297129305')


def rows(name):
    with (DOC / (PREFIX + name)).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def clean(value):
    return str(value).replace('|', r'\|').replace('\r', ' ').replace('\n', ' ')


def same_path_layers(call):
    if call['layer'] != 'Runeterra':
        return 'Not checked by this lower-layer comparison'
    try:
        relative = Path(call['path']).relative_to(RUNETERRA)
    except ValueError:
        return 'Source outside modeled Runeterra root — review'
    layers = [label for label, root in (('Quarior', QUARIOR), ('Azir', ROOT))
              if (root / relative).is_file()]
    return 'Same path exists in ' + ' and '.join(layers) if layers else 'No same-path Quarior or Azir file found'


def render():
    known = defaultdict(list)
    case_variants = defaultdict(list)
    for row in rows('reviewed character paths.csv'):
        known[row['character_id']].append(row)
        case_variants[row['character_id'].casefold()].append(row)
    calls = [r for r in rows('scripted character call leads.csv')
             if r['operation'] == 'recruit_character']
    lines = ['# Scripted recruitment leads and catalog matches', '',
             'This lists literal recruit calls in the existing script scan and case-preserved exact ID matches anywhere in the country ledger. A case-only match is a separate lead, not proof of engine case handling. A match does not prove the caller recruits for that country: inspect scope, conditions, layer precedence and reachability. Same-name aliases do not match automatically. Block-form or dynamic effects and unscanned directories may be missing.', '',
             'Refresh with `python -B tools/report_scripted_recruit_matches.py`; check freshness with `--check`. The catalog checkpoint hashes the source scan and its input files.', '',
             'Same-path files are evidence of a competing layer, not proof of the active playset or effective load order.', '',
             '| Character ID | Script source | Exact country-ledger matches | Other same-path files |', '| --- | --- | --- | --- |']
    for call in sorted(calls, key=lambda r: (r['character_id'].casefold(), r['layer'], r['path'], int(r['line']))):
        matches = known.get(call['character_id'], [])
        text = '; '.join(f"{r['country_tag']}: {r['identity']} ({r['kind']})" for r in matches)
        if not text:
            variants = sorted({r['character_id'] for r in case_variants.get(call['character_id'].casefold(), [])})
            text = '**No exact ID match — review**' + ('; case-only leads: ' + ', '.join(variants) if variants else '')
        source = f"{call['layer']}: {call['path']}:{call['line']}"
        lines.append(f"| `{clean(call['character_id'])}` | {clean(source)} | {clean(text)} | {clean(same_path_layers(call))} |")
    lines += ['', f'{len(calls)} scanned literal calls; {sum(not known.get(c["character_id"]) for c in calls)} lack any exact ID match. These are source-lead counts, not completeness or runtime counts.', '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = render()
    if args.check:
        if not REPORT.is_file() or REPORT.read_text(encoding='utf-8') != result:
            raise SystemExit('Scripted recruitment review missing or stale; regenerate it.')
        print('Scripted recruitment review matches its ledgers; gameplay is not verified.')
    else:
        REPORT.write_text(result, encoding='utf-8', newline='\n')
        print(f'Wrote {REPORT}; matches do not establish recipient or reachability.')


if __name__ == '__main__':
    main()
