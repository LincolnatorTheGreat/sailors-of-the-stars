#!/usr/bin/env python3
"""scenetool — reorder, insert and renumber StoryLine scenes, and rewrite every
wikilink to the renamed files, in one step.

Lives at  StoryLine/sailors-of-the-stars/Tools/scenetool.py
Docs:     [[Working With AI Assistants#Reordering and inserting scenes — scenetool]]

Numbering model (locked — 2026-09-29, Lincoln):
  * Every act (= book) numbers its scenes from 1:  sequence 1..n within the act.
  * chapter == sequence (one scene per chapter).
  * Filename = "AA-SS <name>.md" (zero-padded act, zero-padded sequence),
    in Scenes/Act N/.  <name> is the part of the old filename after the prefix.
  * Only the acts an operation touches are renumbered.

DRY RUN BY DEFAULT.  Nothing is written unless you pass --apply.

Commands
  list      [--act N]                      show scenes in order
  check     [--act N]                      report numbering problems (exit 1 if any)
  normalize (--act N ... | --all)          renumber acts 1..n in their current order
  move      SCENE (--to POS | --after SCENE | --before SCENE) [--act N]
  insert    STUB  --act N (--to POS | --after SCENE | --before SCENE)
                                           convert a "SceneNotes/<Title> - scene.md" stub
                                           into a scene and place it

SCENE may be  "1:44"  (act:sequence), a filename ("01-44 The Killer Unleashed"),
or a unique, case-insensitive fragment of the title or filename.
--to POS is the position the scene ends up at (1 = first).
--after/--before take a SCENE in the target act.

Common options
  --apply                 write the changes (otherwise print the plan only)
  --project DIR           project folder (default: the folder above Tools/)
  --plugin-state          also rewrite renamed scene paths in System/board.json
                          (corkboard positions) and System/manuscript-state.json.
                          Off by default: AGENTS.md says never edit System/.
                          Use only when Lincoln asks.
  --report-prose          after the plan, list "ch. N" mentions of renumbered
                          chapters (prose is never rewritten automatically)
  --date YYYY-MM-DD       date written to `modified:` (default: today)
"""

import argparse
import datetime as _dt
import json
import os
import re
import sys
import signal
import unicodedata

PREFIX_RE = re.compile(r'^(\d+)-(\d+(?:\.\d+)?)\s+(.*)$')
FORBIDDEN = re.compile(r'[\\/:*?"<>|#^\[\]]')


def nfc(s):
    return unicodedata.normalize('NFC', s)


# ---------------------------------------------------------------- frontmatter

def split_frontmatter(text):
    """Return (fm_lines, body) or (None, text) if no frontmatter."""
    if not text.startswith('---'):
        return None, text
    lines = text.split('\n')
    if lines[0].strip() != '---':
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == '---':
            return lines[1:i], '\n'.join(lines[i + 1:])
    return None, text


def fm_get(fm, key):
    for line in fm:
        m = re.match(r'^' + re.escape(key) + r':\s*(.*)$', line)
        if m:
            v = m.group(1).strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in '"\'':
                v = v[1:-1]
            return v
    return None


def fm_set(fm, key, value, after=('title', 'type')):
    """Set a top-level scalar key; insert after the first key in `after` found."""
    for i, line in enumerate(fm):
        if re.match(r'^' + re.escape(key) + r':', line):
            fm[i] = f'{key}: {value}'
            return fm
    for a in after:
        for i, line in enumerate(fm):
            if re.match(r'^' + re.escape(a) + r':', line):
                fm.insert(i + 1, f'{key}: {value}')
                return fm
    fm.append(f'{key}: {value}')
    return fm


def join_frontmatter(fm, body):
    return '---\n' + '\n'.join(fm) + '\n---\n' + body


# ---------------------------------------------------------------- the model

class Scene:
    def __init__(self, path, project):
        self.path = path
        self.orig_path = path
        self.project = project
        with open(path, encoding='utf-8') as f:
            self.text = f.read()
        self.fm, self.body = split_frontmatter(self.text)
        base = nfc(os.path.basename(path)[:-3])
        self.stem = base
        m = PREFIX_RE.match(base)
        self.name = m.group(3) if m else base
        self.title = fm_get(self.fm or [], 'title') or self.name
        self.act = self._num(fm_get(self.fm or [], 'act'))
        self.seq = self._num(fm_get(self.fm or [], 'sequence'))
        self.chapter = self._num(fm_get(self.fm or [], 'chapter'))
        # results of planning
        self.new_act = self.act
        self.new_seq = self.seq

    @staticmethod
    def _num(v):
        if v in (None, ''):
            return None
        try:
            f = float(v)
            return int(f) if f.is_integer() else f
        except ValueError:
            return None

    def is_scene(self):
        return self.fm is not None and fm_get(self.fm, 'type') == 'scene'

    def new_stem(self):
        return f'{int(self.new_act):02d}-{int(self.new_seq):02d} {self.name}'

    def new_path(self):
        return os.path.join(self.project, 'Scenes', f'Act {int(self.new_act)}',
                            self.new_stem() + '.md')

    def label(self):
        return f'{self.act}:{self.seq}'


def load_scenes(project):
    scenes = []
    root = os.path.join(project, 'Scenes')
    for d, _, files in os.walk(root):
        for fn in files:
            if fn.endswith('.md'):
                s = Scene(os.path.join(d, fn), project)
                if s.is_scene():
                    scenes.append(s)
    return scenes


def act_order(scenes, act):
    xs = [s for s in scenes if s.act == act]
    return sorted(xs, key=lambda s: (s.seq if s.seq is not None else 1e9, s.stem))


def find_scene(scenes, ref, act=None):
    ref = nfc(ref.strip())
    if ref.endswith('.md'):
        ref = ref[:-3]
    ref = os.path.basename(ref)
    m = re.match(r'^(\d+):(\d+(?:\.\d+)?)$', ref)
    pool = [s for s in scenes if act is None or s.act == act]
    if m:
        a, q = int(m.group(1)), Scene._num(m.group(2))
        hits = [s for s in scenes if s.act == a and s.seq == q]
    else:
        hits = [s for s in pool if s.stem == ref]
        if not hits:
            low = ref.lower()
            hits = [s for s in pool if low in s.stem.lower() or low in s.title.lower()]
    if len(hits) != 1:
        where = f' in act {act}' if act is not None else ''
        if not hits:
            sys.exit(f'error: no scene matches "{ref}"{where}')
        sys.exit(f'error: "{ref}" is ambiguous{where}: ' +
                 ', '.join(s.stem for s in hits))
    return hits[0]


# ---------------------------------------------------------------- planning

def place(order, scene, to=None, after=None, before=None):
    """Return a new list with `scene` placed; `order` must not contain it."""
    order = [s for s in order if s is not scene]
    if to is not None:
        idx = max(1, min(int(to), len(order) + 1)) - 1
    elif after is not None:
        idx = order.index(after) + 1
    elif before is not None:
        idx = order.index(before)
    else:
        idx = len(order)
    order.insert(idx, scene)
    return order


def renumber(order, act):
    for i, s in enumerate(order, 1):
        s.new_act = act
        s.new_seq = i


# ---------------------------------------------------------------- links

def vault_root(project):
    d = os.path.abspath(project)
    while True:
        if os.path.isdir(os.path.join(d, '.obsidian')):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            return os.path.abspath(project)
        d = parent


def rewrite_links(text, mapping):
    """Rewrite [[old]] / [[old|x]] / [[old#h]] / [[old\\|x]] / [[path/old...]]
    (also embeds) in one pass, so renames cannot cascade."""
    if not mapping:
        return text, 0
    count = 0
    names = sorted(mapping, key=len, reverse=True)
    alt = '|'.join(re.escape(n) for n in names)
    rx = re.compile(r'(\[\[)((?:[^\[\]|#\n]*/)?)(' + alt + r')(\.md)?(?=\]\]|\||#|\\\|)')

    def sub(m):
        nonlocal count
        count += 1
        path = m.group(2)
        new = mapping[m.group(3)]
        if path:
            path = re.sub(r'Act \d+/', f'Act {int(new.split("-")[0])}/', path)
        return m.group(1) + path + new + (m.group(4) or '')

    return rx.sub(sub, nfc(text)), count


def md_files(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if not x.startswith('.')]
        for fn in files:
            if fn.endswith('.md'):
                yield os.path.join(d, fn)


# ---------------------------------------------------------------- execution

def build_changes(scenes, touched_acts, date):
    """Return (renames, field_changes) for scenes in touched acts."""
    renames, changes = [], []
    for s in scenes:
        if s.new_act not in touched_acts and s.act not in touched_acts:
            continue
        fields = {}
        if s.act != s.new_act:
            fields['act'] = s.new_act
        if s.seq != s.new_seq:
            fields['sequence'] = s.new_seq
        if s.chapter != s.new_seq:
            fields['chapter'] = s.new_seq
        if fields:
            changes.append((s, fields))
        if nfc(os.path.normpath(s.path)) != nfc(os.path.normpath(s.new_path())):
            renames.append(s)
    return renames, changes


def print_plan(renames, changes, mapping):
    if not renames and not changes:
        print('Nothing to do: numbering is already correct.')
        return
    print(f'Scene files changed: {len({id(s) for s, _ in changes} | {id(s) for s in renames})}')
    for s, fields in sorted(changes, key=lambda c: (c[0].new_act, c[0].new_seq)):
        f = ', '.join(f'{k} {getattr(s, "seq" if k == "sequence" else k)}→{v}'
                      for k, v in fields.items())
        print(f'  {s.stem}  [{f}]')
    if mapping:
        print('Renames:')
        for old, new in mapping.items():
            print(f'  {old}  →  {new}')


def write_journal(project, renames, changes, mapping, date):
    d = os.path.join(project, 'Tools', 'logs')
    os.makedirs(d, exist_ok=True)
    stamp = _dt.datetime.now().strftime('%Y-%m-%d_%H%M%S')
    rec = {'date': date,
           'renames': [[os.path.relpath(s.orig_path, project), os.path.relpath(s.new_path(), project)]
                       for s in renames],
           'links': mapping,
           'fields': [[s.stem, {k: v for k, v in f.items()}] for s, f in changes]}
    p = os.path.join(d, f'scenetool_{stamp}.json')
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(rec, f, indent=2, ensure_ascii=False)
    return p


def apply(project, scenes, renames, changes, mapping, date, plugin_state):
    root = vault_root(project)
    print(f'Journal: {os.path.relpath(write_journal(project, renames, changes, mapping, date), project)}')
    # 1. frontmatter
    for s, fields in changes:
        fm = list(s.fm)
        for k, after in (('sequence', ('title', 'type')),
                         ('act', ('sequence', 'title')),
                         ('chapter', ('act', 'sequence', 'title'))):
            if k in fields:
                fm_set(fm, k, fields[k], after=after)
        fm_set(fm, 'modified', date, after=('created', 'title'))
        s.fm = fm
        s.text = join_frontmatter(fm, s.body)
        with open(s.path, 'w', encoding='utf-8') as f:
            f.write(s.text)
    # 2. renames, two-phase so swaps never collide
    temps = []
    for i, s in enumerate(renames):
        tmp = s.path + f'.scenetool-tmp{i}'
        os.rename(s.path, tmp)
        temps.append((s, tmp))
    for s, tmp in temps:
        dst = s.new_path()
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.exists(dst):
            sys.exit(f'error: {dst} already exists (left {tmp} in place)')
        os.rename(tmp, dst)
        s.path = dst
    # 3. links, whole vault
    total, files = 0, 0
    for p in md_files(root):
        with open(p, encoding='utf-8') as f:
            txt = f.read()
        new, n = rewrite_links(txt, mapping)
        if n:
            with open(p, 'w', encoding='utf-8') as f:
                f.write(new)
            total += n
            files += 1
    print(f'Links rewritten: {total} in {files} files.')
    # 4. plugin state (board positions, last-open scene)
    if plugin_state and mapping:
        rel = os.path.relpath(os.path.abspath(project), root)
        if rel == '.':
            rel = os.path.join('StoryLine', os.path.basename(os.path.abspath(project)))
        pmap = {}
        for s in renames:
            old_rel = os.path.relpath(s.orig_path, project).replace(os.sep, '/')
            new_rel = os.path.relpath(s.path, project).replace(os.sep, '/')
            pmap[nfc(f'{rel}/{old_rel}')] = f'{rel}/{new_rel}'
        for fn in ('board.json', 'manuscript-state.json'):
            p = os.path.join(project, 'System', fn)
            if not os.path.exists(p):
                continue
            with open(p, encoding='utf-8') as f:
                raw = f.read()
            try:
                data = json.loads(raw)
            except ValueError:
                continue

            def fix(o):
                if isinstance(o, dict):
                    return {pmap.get(nfc(k), k): fix(v) for k, v in o.items()}
                if isinstance(o, list):
                    return [fix(v) for v in o]
                if isinstance(o, str):
                    return pmap.get(nfc(o), o)
                return o
            new = fix(data)
            if new != data:
                with open(p, 'w', encoding='utf-8') as f:
                    json.dump(new, f, indent=None if '\n' not in raw.strip() else 2,
                              ensure_ascii=False)
                print(f'Updated System/{fn}.')


def report_prose(project, changes):
    old_to_new = {}
    for s, fields in changes:
        if s.seq is not None and s.seq != s.new_seq:
            old_to_new[s.seq] = s.new_seq
    if not old_to_new:
        return
    print('\nProse mentions of renumbered chapters (NOT rewritten — review by hand;'
          ' numbers may belong to other books):')
    rx = re.compile(r'\bch(?:apter)?s?\.?\s*(\d+)\b', re.I)
    for p in md_files(project):
        with open(p, encoding='utf-8') as f:
            for ln, line in enumerate(f, 1):
                hits = [int(m.group(1)) for m in rx.finditer(line) if int(m.group(1)) in old_to_new]
                if hits:
                    rel = os.path.relpath(p, project)
                    print(f'  {rel}:{ln}: ' + ', '.join(f'{h}→{old_to_new[h]}' for h in hits))


# ---------------------------------------------------------------- commands

def cmd_list(scenes, args):
    acts = [args.act] if args.act else sorted({s.act for s in scenes if s.act is not None})
    for a in acts:
        print(f'Act {a}')
        for s in act_order(scenes, a):
            print(f'  {s.seq!s:>4}  ch {s.chapter!s:>4}  {s.stem}')


def cmd_check(scenes, args):
    problems = []
    acts = [args.act] if args.act else sorted({s.act for s in scenes if s.act is not None})
    for s in scenes:
        if s.act is None or s.seq is None:
            problems.append(f'{s.stem}: missing act or sequence')
    for a in acts:
        order = act_order(scenes, a)
        for i, s in enumerate(order, 1):
            if s.seq != i:
                problems.append(f'Act {a}: {s.stem} has sequence {s.seq}, expected {i}')
            if s.chapter != i:
                problems.append(f'Act {a}: {s.stem} has chapter {s.chapter}, expected {i}')
            exp = f'{int(a):02d}-{i:02d} {s.name}'
            if s.stem != exp:
                problems.append(f'Act {a}: filename "{s.stem}" should be "{exp}"')
            folder = os.path.basename(os.path.dirname(s.path))
            if folder != f'Act {int(a)}':
                problems.append(f'Act {a}: {s.stem} is in folder "{folder}"')
            nf = fm_get(s.fm, 'notesFile')
            if nf:
                tail = nf.split('SceneNotes/', 1)[-1]
                if not os.path.exists(os.path.join(s.project, 'SceneNotes', tail)):
                    problems.append(f'Act {a}: {s.stem}: notesFile not found ({tail})')
    for p in problems:
        print(p)
    print(f'{len(problems)} problem(s).')
    return 1 if problems else 0


def finish(project, scenes, touched, args):
    renames, changes = build_changes(scenes, touched, args.date)
    mapping = {s.stem: s.new_stem() for s in renames if s.stem != s.new_stem()}
    print_plan(renames, changes, mapping)
    if args.report_prose:
        report_prose(project, changes)
    if args.apply and (renames or changes):
        apply(project, scenes, renames, changes, mapping, args.date, args.plugin_state)
        print('Applied.')
    elif renames or changes:
        print('\nDry run. Re-run with --apply to write these changes.')


def cmd_normalize(project, scenes, args):
    acts = sorted({s.act for s in scenes if s.act is not None}) if args.all else args.act_list
    if not acts:
        sys.exit('error: give --act N (repeatable) or --all')
    for a in acts:
        renumber(act_order(scenes, a), a)
    finish(project, scenes, set(acts), args)


def target_kwargs(scenes, args, act):
    if args.to is not None:
        return dict(to=args.to)
    if args.after:
        return dict(after=find_scene(scenes, args.after, act))
    if args.before:
        return dict(before=find_scene(scenes, args.before, act))
    sys.exit('error: give --to POS, --after SCENE or --before SCENE')


def cmd_move(project, scenes, args):
    s = find_scene(scenes, args.scene)
    src = s.act
    dst = args.act if args.act is not None else src
    kw = target_kwargs(scenes, args, dst)
    if dst != src:
        renumber([x for x in act_order(scenes, src) if x is not s], src)
    renumber(place(act_order(scenes, dst), s, **kw), dst)
    finish(project, scenes, {src, dst}, args)


def cmd_insert(project, scenes, args):
    stub = args.stub
    cands = [stub, os.path.join(project, stub), os.path.join(project, 'SceneNotes', stub),
             os.path.join(project, 'SceneNotes', stub + '.md'),
             os.path.join(project, 'SceneNotes', stub + ' - scene.md')]
    path = next((c for c in cands if os.path.isfile(c)), None)
    if not path:
        sys.exit(f'error: stub not found: {stub}')
    s = Scene(path, project)
    if not s.is_scene():
        sys.exit(f'error: {path} has no `type: scene` frontmatter')
    base = re.sub(r'\s+-\s+scene$', '', s.stem, flags=re.I)
    s.name = FORBIDDEN.sub('', base).strip()
    s.act = s.seq = s.chapter = None
    act = args.act
    if act is None:
        sys.exit('error: insert needs --act N')
    kw = target_kwargs(scenes, args, act)
    scenes.append(s)
    renumber(place(act_order(scenes, act), s, **kw), act)
    # the stub itself: act/sequence/chapter are set, file moves into Scenes/
    renames, changes = build_changes(scenes, {act}, args.date)
    mapping = {x.stem: x.new_stem() for x in renames if x.stem != x.new_stem()}
    print(f'Insert: {os.path.relpath(path, project)}  →  {os.path.relpath(s.new_path(), project)}')
    print_plan(renames, changes, mapping)
    if args.report_prose:
        report_prose(project, changes)
    if args.apply:
        apply(project, scenes, renames, changes, mapping, args.date, args.plugin_state)
        print('Applied.')
    else:
        print('\nDry run. Re-run with --apply to write these changes.')


def main(argv=None):
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    here = os.path.dirname(os.path.abspath(__file__))
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument('--project', default=os.path.dirname(here))
    common.add_argument('--apply', action='store_true')
    common.add_argument('--plugin-state', action='store_true')
    common.add_argument('--report-prose', action='store_true')
    common.add_argument('--date', default=_dt.date.today().isoformat())
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)

    p = sub.add_parser('list', parents=[common]); p.add_argument('--act', type=int)
    p = sub.add_parser('check', parents=[common]); p.add_argument('--act', type=int)
    p = sub.add_parser('normalize', parents=[common])
    p.add_argument('--act', type=int, action='append', dest='act_list')
    p.add_argument('--all', action='store_true')
    for name, pos in (('move', 'scene'), ('insert', 'stub')):
        p = sub.add_parser(name, parents=[common])
        p.add_argument(pos)
        p.add_argument('--act', type=int)
        g = p.add_mutually_exclusive_group()
        g.add_argument('--to', type=int)
        g.add_argument('--after')
        g.add_argument('--before')
    args = ap.parse_args(argv)

    project = os.path.abspath(args.project)
    if not os.path.isdir(os.path.join(project, 'Scenes')):
        sys.exit(f'error: {project} has no Scenes/ folder (use --project)')
    scenes = load_scenes(project)
    if args.cmd == 'list':
        cmd_list(scenes, args)
    elif args.cmd == 'check':
        sys.exit(cmd_check(scenes, args))
    elif args.cmd == 'normalize':
        cmd_normalize(project, scenes, args)
    elif args.cmd == 'move':
        cmd_move(project, scenes, args)
    elif args.cmd == 'insert':
        cmd_insert(project, scenes, args)


if __name__ == '__main__':
    main()
