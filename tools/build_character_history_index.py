"""Index modeled mod history, preserving same-tag path conflicts."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
LAYERS = [('Runeterra', Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701')),
          ('Quarior', Path('E:/SteamLibrary/steamapps/workshop/content/394360/3297129305')),
          ('Azir', ROOT),
          ('Generic', Path('E:/SteamLibrary/steamapps/workshop/content/394360/3047627784'))]
ORDER = {name: i for i, (name, _) in enumerate(LAYERS)}
ROOTS = dict(LAYERS)


def read(name):
    with (DOC/name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def included(row):
    # The raw inventory also includes the integrated checkout and the
    # Freljord add-on. They are separate source configurations, not layers in
    # this saved-playset model; do not assign them an invented precedence.
    if row['layer'] in {'Integrated Runeterra', 'Freljord add-on'}:
        return False
    index = ORDER[row['layer']]
    path = Path(row['path']).relative_to(ROOTS[row['layer']])
    # Quarior's descriptor replaces the whole history/countries directory.
    if index < ORDER['Quarior'] and path.parts[:2] == ('history', 'countries'):
        return False
    return not any((base/path).is_file() for _, base in LAYERS[index+1:])


def main():
    countries = [{'Tag': r['tag'], 'Country': r['country']} for r in read('Runeterra Character Catalog - country coverage.csv')]
    entries = [r for r in read('Runeterra Character Catalog - history entry leads.csv') if included(r)]
    legacy = [r for r in read('Runeterra Character Catalog - legacy leader leads.csv') if included(r)]
    lines = ['# Country starting-character source index', '',
             f'Generated from {len(countries)} country coverage entries. This models Runeterra → Quarior → local Azir → Generic as in the saved League of Legends playset: Quarior replaces the history/countries directory and higher-layer same-path files override lower ones. Different filenames for one tag remain together. The currently selected launcher playset differs; this index is not runtime evidence. Conditions, event-created characters, other recruitment paths, aliases and portraits remain unreviewed.', '',
             '| Tag | Country | Modern character history statements | Legacy leader names |', '| --- | --- | --- | --- |']
    for country in countries:
        tag = country['Tag']
        modern = '; '.join(dict.fromkeys(f"{x['operation']} {x['target']} ({x['layer']})" for x in entries if x['tag'] == tag)) or 'No literal statement found'
        names = '; '.join(dict.fromkeys(f"{x['name_or_key'] or '[unnamed]'} ({x['layer']})" for x in legacy if x['tag'] == tag)) or 'No legacy block found'
        lines.append(f"| {tag} | {country['Country'].replace('|', '/')} | {modern.replace('|', '/')} | {names.replace('|', '/')} |")
    (DOC/'Runeterra Character Catalog - country history index.md').write_text('\n'.join(lines)+'\n', encoding='utf-8')
    print(f'{len(countries)} countries; {len(entries)} modern history statements; {len(legacy)} legacy blocks in modeled layers')


if __name__ == '__main__':
    main()
