#!/usr/bin/env python3
"""Create an unpublished note in a Jekyll collection; never overwrite a file."""
import argparse
import datetime
import re
import unicodedata
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('title', help='Title of the new note, in quotes')
parser.add_argument('--topic', choices=('qit', 'sos', 'privacy', 'papers'), default='qit',
                    help='Collection for the note (default: qit)')
parser.add_argument('--date', default=datetime.date.today().isoformat(),
                    help='Date metadata, YYYY-MM-DD (default: today)')
args = parser.parse_args()
if not args.title.strip():
    parser.error('The title must contain at least one non-space character.')
if any(ord(char) < 32 or ord(char) == 127 for char in args.title):
    parser.error('The title must be a single line without control characters.')
if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', args.date):
    parser.error('--date must use YYYY-MM-DD.')
try:
    datetime.date.fromisoformat(args.date)
except ValueError:
    parser.error('--date must be a valid calendar date in YYYY-MM-DD format.')

root = Path(__file__).resolve().parents[1]
ascii_title = unicodedata.normalize('NFKD', args.title).encode('ascii', 'ignore').decode()
slug = re.sub(r'[^a-z0-9]+', '-', ascii_title.lower()).strip('-')[:120].rstrip('-') or 'new-note'
target = root / ('_' + args.topic) / (slug + '.md')
template_name = 'paper.md' if args.topic == 'papers' else 'daily-note.md'
template = (root / 'templates' / template_name).read_text(encoding='utf-8')
# One substitution pass prevents placeholder-looking text inside a title from
# being interpreted as another placeholder.
values = {'TITLE_GOES_HERE': args.title.replace("'", "''"),
          'DATE_GOES_HERE': args.date}
template = re.sub(r'TITLE_GOES_HERE|DATE_GOES_HERE',
                  lambda match: values[match.group(0)], template)
target.parent.mkdir(exist_ok=True)
try:
    with target.open('x', encoding='utf-8') as handle:
        handle.write(template)
except FileExistsError:
    parser.error('A note with this filename already exists: ' + str(target.relative_to(root)))
print(target)
print('Preview with: bundle exec jekyll serve --livereload --unpublished')
print('When ready, set published: true (or remove that key), then commit the file.')
