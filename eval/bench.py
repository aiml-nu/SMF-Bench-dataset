"""Shared SMF-Bench evaluation code: load items, build prompts, parse answers, score.

Used by both closed_source/ and open_source/ runners so every model gets identical
prompts and scoring.
"""
import json, glob, os, re, random, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
QA_DIR = os.path.join(ROOT, 'QA_v3')
EVAL_DIR = os.path.join(ROOT, 'evaluation')
PROMPT_VERSION = 'v1'

SYSTEM = ("You are taking an exam on sheet metal forming. Answer from your own knowledge. "
          "Think as needed, then follow the answer format exactly.")


def load_items():
    items = []
    for f in sorted(glob.glob(os.path.join(QA_DIR, 'QA_*.jsonl'))):
        for line in open(f, encoding='utf-8'):
            if line.strip():
                r = json.loads(line)
                if 'id' in r:
                    items.append(r)
    return items


def pilot_ids(items, n=100, seed=2027):
    """Fixed stratified sample: per level, proportional to the level's share."""
    path = os.path.join(EVAL_DIR, 'pilot_ids.json')
    if os.path.exists(path):
        return json.load(open(path))
    rng = random.Random(seed)
    by = collections.defaultdict(list)
    for i in items:
        by[i['level']].append(i['id'])
    ids = []
    for lv in sorted(by):
        k = round(n * len(by[lv]) / len(items))
        ids += rng.sample(sorted(by[lv]), k)
    json.dump(ids, open(path, 'w'), indent=0)
    return ids


def _options(i):
    return '\n'.join(f'{k}) {v}' for k, v in i['options'].items())


def load_variant(name):
    """Load a QA_v3/variants/<name>.jsonl file (e.g. L1_open)."""
    path = os.path.join(QA_DIR, 'variants', name + '.jsonl')
    return [json.loads(l) for l in open(path, encoding='utf-8') if l.strip()]


def build_prompt(i):
    if i.get('type') == 'open_short':
        return f"{i['stem']}\n\nAnswer concisely, in at most 80 words."
    lv = i['level']
    if lv == 1:
        return (f"{i['stem']}\n\n{_options(i)}\n\nExactly one option is correct. "
                "End your reply with a final line of the form:\nAnswer: <letter>")
    if lv == 2:
        return (f"{i['stem']}\n\n{_options(i)}\n\nOne or more options are correct; select all that are correct. "
                "End your reply with a final line listing the letters, for example:\nAnswer: A, C")
    if lv == 3:
        return (f"{i['stem']}\n\nGive the final result in {i['unit']}. "
                "End your reply with a final line containing only the number, for example:\nAnswer: 12.5")
    return (f"{i['stem']}\n\nAnswer in at most 250 words, explaining the relevant mechanisms and reasoning.")


# Knowledge-base (open-book) condition: same question prompt, retrieved context in front, adjusted system prompt.
PROMPT_VERSION_KB = 'v1-kb'
SYSTEM_KB = ("You are taking an exam on sheet metal forming. Reference material retrieved from a sheet metal forming "
             "knowledge base is given before the question. Use it where it is relevant and correct; otherwise answer "
             "from your own knowledge. Think as needed, then follow the answer format exactly.")


def build_prompt_kb(i, context):
    return f"Reference material:\n\n{context}\n\n---\n\nQuestion:\n{build_prompt(i)}"


ANS =re.compile(r'answer\s*[:：]\s*(.+)', re.I)
BARE_LET = re.compile(r'^[A-E](\s*,\s*[A-E])*$')
BARE_NUM = re.compile(r'^-?\d[\d,]*(\.\d+)?([eE][-+]?\d+)?$')


def parse(i, text, strict=False):
    """Return the parsed answer, or None if the reply has no usable answer line.
    Without an 'Answer:' line, a last line that is only the answer (a number, or letters such as 'A, C')
    is accepted (rule v2, 2026-10-28); strict=True gives the old rule (no 'Answer:' line = unparsed)."""
    if text is None:
        return None
    lv = i['level']
    if lv == 4:
        return text.strip()
    m = ANS.findall(text.replace('**', ''))
    if not m:
        lines = [l for l in text.replace('**', '').strip().splitlines() if l.strip()]
        last = lines[-1].strip().rstrip('.').strip() if lines and not strict else ''
        bare = BARE_LET if lv in (1, 2) else BARE_NUM
        if not bare.match(last):
            return None
        m = [last]
    a = m[-1].strip()
    if lv == 1:
        x = re.findall(r'\b([A-D])\b', a.upper())
        return x[0] if len(x) == 1 else None
    if lv == 2:
        x = sorted(set(re.findall(r'\b([A-E])\b', a.upper())))
        return x or None
    a = a.replace(',', '').replace('−', '-')
    a = re.sub(r'\s*[×x*]\s*10\s*\^\s*', 'e', a)  # e.g. 2.5 x 10^3
    a = re.sub(r'\s*[×x]\s*10([⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)',  # e.g. 3.97 × 10⁻⁵
               lambda m: 'e' + m.group(1).translate(str.maketrans('⁻⁺⁰¹²³⁴⁵⁶⁷⁸⁹', '-+0123456789')), a)
    x = re.findall(r'-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?', a)
    return float(x[0]) if x else None


def score(i, pred):
    """L1/L3: 0/1. L2: exact-set 0/1 plus per-option accuracy. L4: None (needs judge)."""
    lv = i['level']
    if lv == 4:
        return {'correct': None}
    if pred is None:
        return {'correct': 0, 'parsed': False, **({'option_acc': 0.0} if lv == 2 else {})}
    if lv == 1:
        return {'correct': int(pred == i['answer']), 'parsed': True}
    if lv == 2:
        key = set(i['answer'])
        opt = sum((k in pred) == (k in key) for k in i['options']) / len(i['options'])
        return {'correct': int(set(pred) == key), 'option_acc': opt, 'parsed': True}
    return {'correct': int(abs(pred - float(i['answer'])) <= float(i['tolerance'])), 'parsed': True}
