"""Generate raw character source leads; this is not an effective-load parser."""
import argparse
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
LAYERS = [('Runeterra', Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701')),
          ('Quarior', Path('E:/SteamLibrary/steamapps/workshop/content/394360/3297129305')),
          ('Integrated Runeterra', Path('E:/Local Repo/Runeterra/Runeterra')),
          ('Freljord add-on', Path('E:/SteamLibrary/steamapps/workshop/content/394360/3475789614')),
          ('Azir', ROOT),
          ('Generic', Path('E:/SteamLibrary/steamapps/workshop/content/394360/3047627784'))]
TOKENS = re.compile(r'"(?:\\.|[^"\\])*"|\#.*?$|[{}=]|[^\s{}=#]+', re.M)


def tokens(path):
    text = path.read_text(encoding='utf-8-sig', errors='replace')
    for m in TOKENS.finditer(text):
        if not m.group().startswith('#'):
            yield m.group(), text.count('\n', 0, m.start()) + 1


def objects(path):
    """Yield direct children of characters = { ... }, preserving source lines."""
    t = list(tokens(path))
    for i in range(len(t)-2):
        if t[i][0].lower() != 'characters' or t[i+1][0] != '=' or t[i+2][0] != '{':
            continue
        depth, j = 1, i + 3
        while j < len(t) and depth:
            v, line = t[j]
            if depth == 1 and j+2 < len(t) and t[j+1][0] == '=' and t[j+2][0] == '{':
                start = j
                j += 3
                nested = 1
                while j < len(t) and nested:
                    nested += (t[j][0] == '{') - (t[j][0] == '}')
                    j += 1
                body = [x[0] for x in t[start+3:j-1]]
                name = next((body[k+2].strip('"') for k in range(len(body)-2)
                             if body[k] == 'name' and body[k+1] == '='), '')
                roles = sorted(set(body) & {'country_leader','corps_commander','field_marshal','navy_leader','advisor','operative'})
                yield v, line, name, ', '.join(roles)
                continue
            depth += (v == '{') - (v == '}')
            j += 1


def write(path, rows, fields, check=False):
    if check:
        if not path.is_file():
            raise SystemExit(f'Source index missing: {path}')
        with path.open(encoding='utf-8-sig', newline='') as f:
            reader = csv.DictReader(f)
            expected = [{key: str(row.get(key, '')) for key in fields} for row in rows]
            if reader.fieldnames != fields or list(reader) != expected:
                raise SystemExit(f'Source index is stale: {path}; regenerate and reconcile it')
        return
    with path.open('w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fields)
        w.writeheader()
        w.writerows(rows)


def generate(check=False):
    with (DOC/'technology-990/World Country Evidence.csv').open(encoding='utf-8-sig', newline='') as f:
        tags = {r['Tag'] for r in csv.DictReader(f)}
    # The coverage ledger includes newer, add-on and deliberately provisional
    # countries that the older world evidence predates. Treat their histories
    # as source leads without asserting that the layer is active.
    with (DOC/'Runeterra Character Catalog - country coverage.csv').open(encoding='utf-8-sig', newline='') as f:
        tags.update(r['tag'].upper() for r in csv.DictReader(f) if r['tag'])
    # Include newly authored local country histories even when the older world ledger is stale.
    for layer, root in LAYERS:
        if layer not in ('Azir', 'Generic'):
            continue
        for p in (root/'history/countries').glob('*.txt'):
            match = re.match(r'^([A-Za-z0-9]{3})\s*-', p.name)
            if match:
                tags.add(match.group(1).upper())
    defs, entries, legacy = [], [], []
    for layer, root in LAYERS:
        for p in sorted((root/'common/characters').glob('*.txt')):
            for ident, line, name, roles in objects(p):
                defs.append(dict(layer=layer, path=str(p), line=line, character_id=ident,
                                 name_or_key=name, roles=roles, review='unassessed'))
        for p in sorted((root/'history/countries').glob('*.txt')):
            match = re.match(r'^([A-Za-z0-9]{3})\s*-', p.name)
            if not match or match.group(1).upper() not in tags:
                continue
            ts = list(tokens(p))
            for i, (value, line) in enumerate(ts[:-2]):
                if value in {'recruit_character','promote_character','retire_character'} and ts[i+1][0] == '=' and ts[i+2][0] != '{':
                    entries.append(dict(tag=match.group(1).upper(), layer=layer, path=str(p),
                                        line=line, operation=value, target=ts[i+2][0].strip('"'),
                                        review='unassessed: check scope and effective file'))
                if value in {'recruit_character','promote_character','retire_character'} and ts[i+1][0] == '=' and ts[i+2][0] == '{':
                    depth, j = 1, i + 3
                    while j < len(ts) and depth:
                        token = ts[j][0]
                        if (depth == 1 and token == 'character' and j + 2 < len(ts)
                                and ts[j+1][0] == '=' and ts[j+2][0] not in {'{', '}', '='}):
                            entries.append(dict(tag=match.group(1).upper(), layer=layer, path=str(p),
                                                line=line, operation=value, target=ts[j+2][0].strip('"'),
                                                review='unassessed block form: check scope and effective file'))
                        depth += (token == '{') - (token == '}')
                        j += 1
                if value != 'create_country_leader' or ts[i+1][0] != '=' or ts[i+2][0] != '{':
                    continue
                depth, j, direct = 1, i + 3, []
                while j < len(ts) and depth:
                    token = ts[j][0]
                    if depth == 1:
                        direct.append(token)
                    depth += (token == '{') - (token == '}')
                    j += 1
                def field(key):
                    return next((direct[k+2].strip('"') for k in range(len(direct)-2)
                                 if direct[k] == key and direct[k+1] == '='), '')
                legacy.append(dict(tag=match.group(1).upper(), layer=layer, path=str(p),
                                   line=line, name_or_key=field('name'), ideology=field('ideology'),
                                   picture=field('picture'), review='unassessed: check scope and effective file'))
    write(DOC/'Runeterra Character Catalog - all definition leads.csv', defs,
          ['layer','path','line','character_id','name_or_key','roles','review'], check)
    write(DOC/'Runeterra Character Catalog - history entry leads.csv', entries,
          ['tag','layer','path','line','operation','target','review'], check)
    write(DOC/'Runeterra Character Catalog - legacy leader leads.csv', legacy,
          ['tag','layer','path','line','name_or_key','ideology','picture','review'], check)
    print(f'{len(defs)} definition leads; {len(entries)} history entry leads; '
          f'{len(legacy)} legacy leader leads; {len(tags)} country tags')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Compare the index with current sources without writing')
    generate(check=parser.parse_args().check)
