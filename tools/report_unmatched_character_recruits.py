"""Expose exact-ID gaps between recorded history recruits and reviewed paths.

This is a lead generator, not a proof of active layers, distinct people, or
complete recruitment coverage. It consumes the existing static source scan.
"""
import argparse
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
PREFIX = 'Runeterra Character Catalog - '
HISTORY = DOC / (PREFIX + 'history entry leads.csv')
REVIEWED = DOC / (PREFIX + 'reviewed character paths.csv')
REPORT = DOC / (PREFIX + 'unmatched history recruits.md')
REVIEWS = DOC / (PREFIX + 'history lead reviews.csv')


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as source:
        return list(csv.DictReader(source))


def escape(value):
    return value.replace('|', r'\|').replace('\r', ' ').replace('\n', ' ')


def render():
    reviews = {}
    for review in rows(REVIEWS):
        key = tuple(review[k].casefold() for k in ('tag', 'layer', 'target'))
        if key in reviews:
            raise ValueError(f'duplicate history lead review: {key}')
        reviews[key] = review['assessment']
    reviewed = {(r['country_tag'].casefold(), r['character_id'])
                for r in rows(REVIEWED)}
    case_variants = defaultdict(set)
    for tag, character in reviewed:
        case_variants[(tag, character.casefold())].add(character)
    missing = defaultdict(list)
    found_reviews = set()
    for entry in rows(HISTORY):
        if entry['operation'] != 'recruit_character':
            continue
        key = (entry['tag'].casefold(), entry['target'])
        if key not in reviewed:
            review_key = (key[0], entry['layer'].casefold(), key[1].casefold())
            if review_key in reviews:
                entry['review'] = reviews[review_key]
                found_reviews.add(review_key)
            elif variants := case_variants.get((key[0], key[1].casefold())):
                entry['review'] = ('Case-only country-ledger ID match: ' + ', '.join(sorted(variants)) +
                                   '. Check effective source and engine identifier case handling; not a separate person by itself.')
            missing[entry['tag']].append(entry)
    if reviews.keys() - found_reviews:
        raise ValueError(f'history reviews no longer match unmatched leads: {sorted(reviews.keys() - found_reviews)}')
    lines = [
        '# History recruits without an exact country and character ID record', '',
        'Generated from the existing history-lead and reviewed-path ledgers. '
        'A row is a source lead, not proof of effective load order, an active '
        'recruit, a distinct person, or a missing unit. This scan does not cover '
        'dynamic scripted recruitment or unscanned files. ID spelling is compared '
        'with case preserved; a case-only difference is a lead, not proof of '
        'engine behavior.', '',
        'Refresh with `python -B tools/report_unmatched_character_recruits.py`; '
        'check freshness with `--check`. The broader checkpoint verifies '
        'source snapshots separately.', '',
    ]
    if not missing:
        lines += ['No unmatched exact IDs in the recorded history leads.', '']
    for tag, entries in sorted(missing.items()):
        lines += [f'## {tag}', '', '| ID | Layer and source | Review |', '| --- | --- | --- |']
        for e in sorted(entries, key=lambda x: (x['target'].casefold(), x['layer'], x['path'], x['line'])):
            source = f"{e['layer']}: {e['path']}:{e['line']}"
            lines.append(f"| `{escape(e['target'])}` | {escape(source)} | {escape(e['review'])} |")
        lines.append('')
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = render()
    if args.check:
        if not REPORT.is_file() or REPORT.read_text(encoding='utf-8') != result:
            raise SystemExit('Unmatched recruit report missing or stale; regenerate it.')
        print('Unmatched recruit report matches its ledgers; gameplay is not verified.')
    else:
        REPORT.write_text(result, encoding='utf-8', newline='\n')
        print(f'Wrote {REPORT}; unmatched IDs are source leads only.')


if __name__ == '__main__':
    main()
