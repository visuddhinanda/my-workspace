#!/usr/bin/env python3
"""Assemble glossary tables from out/<dict>/*.tsv + freq_local.jsonl.
Usage: build.py <outdir>"""
import json, sys, glob, os, re

S = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
VINAYA = '/home/ubuntu/workspace/my-workspace/workspace/glossary/vinaya-terms.md'

freq = {}
for line in open(f'{S}/freq_local.jsonl', encoding='utf-8'):
    d = json.loads(line)
    freq[d['q'].lower()] = d['total']

def fq(w):
    return freq.get(w.lower(), freq.get(w.lower().replace(' ', ''), ''))

DEFV = {'abhi': '高', 'bud': '高', 'vinaya': '高', 'pn': '中'}
VAL = {}
for d in DEFV:
    try:
        for l in open(f'{S}/val/{d}.tsv', encoding='utf-8'):
            if l.startswith('#') or not l.strip():
                continue
            p = l.rstrip('\n').split('\t')
            if len(p) >= 3:
                VAL[(d, p[0], p[1])] = p[2]
    except FileNotFoundError:
        pass

def val(d, w, tag):
    if tag == '非术语':
        return ''
    return VAL.get((d, w, tag), DEFV[d])

def esc(s):
    return s.replace('|', '／').strip()

DICTS = {
    'abhi': ('abhi-terms.md', '论藏术语表（abhi-terms）',
             '《Pali Viet Abhidhamma Terms》（越南文，dict_text/vi/abhi-terms-paper）'),
    'bud': ('buddhist-terms.md', '佛学术语表（buddhist-terms）',
            '《Buddhist Dictionary》（英文，dict_text/en/buddhist-paper）'),
    'pn': ('proper-names.md', '专有名词表（proper-names）',
           '《Pali Proper Names》（英文，dict_text/en/proper-names-paper）'),
}

HEAD = '''# {title}

> **给 agent 用的术语表。** 翻译、改稿时，把待译段落里出现的词条行注入提示词。用法与 [`vinaya-terms.md`](vinaya-terms.md) 相同，分类规则见 [`README.md`](README.md)「术语四分类」。

## 使用方法（agent 必读）

1. **找候选**：按词干在第 1 列查找（巴利词有格变化）。复合词先整体查，查不到再拆。

   ```bash
   grep -iE '^\\| (rūpa|vedanā) ' workspace/glossary/{fname}
   ```

2. **看「类」列判定**：
   - `0`：普通词，不是术语，照常翻译，不加标记；
   - `1`：任何地方都是术语、无歧义 → 命中即用 `[[巴利词]]`；
   - `2`：任何地方都是术语、有歧义 → 按语境选 tag 相符的一行，写 `[[巴利词@tag]]`；
   - `3`／`4`：有些场合是术语 → 语境符合某个术语行就用该行（tag 空写 `[[巴利词]]`，有值写 `[[巴利词@tag]]`）；语境属 `非术语` 行时照常翻译，不加标记。
   - 拿不准就列给用户确认，不要猜。只注入命中的行，不要整表注入。
3. **译名**：「中文译名」是渲染后的中文，用来理解和核对；「解释」只用来判断语境，不写进译文。WikiPali 上须有 word、tag 都相同的词条才能渲染，没有就提示用户新建（word、tag 建后不能改，先确认）。
4. **词频**：WikiPali `GET /v2/case` 同算法（首选词根全部词形在巴利语料中的词次合计），供判断常用度。
5. **解释价值**：「低」＝一般读者看得懂，无需解释；「中」＝常听说但需一句话说明（专名默认为中）；「高」＝佛教专门概念，不解释看不懂。非术语行不评。由 claude-opus-5-5 评定，用户尚未确认。
6. **重定向列**：有值的行是异体拼写（如 viriya→vīriya、saṅk→saṃk），按重定向所指的词条处理，用那个词条的 word、tag 写术语标记。
7. **WikiPali 列**：WikiPali 公共术语表里与本表不同的译名，仅供核对。
8. **表里没有的词**：判断是术语的，先提示用户是否添加，不要自行决定。

## 体例

- 来源：{src}。由 claude-opus-5-5 整理，2026-12-15。共 {nw} 个词、{nr} 行（类 0：{c0} 词，类 1：{c1}，类 2：{c2}，类 3：{c3}，类 4：{c4}）。
- 译名风格跟随用户术语表（比库、比库尼、甘马、伍波萨他、巴帝摩卡、阿拉汉……），论藏术语用通行汉译；均为机器整理，**用户尚未确认**。
- 排序：按原词典顺序。

## 术语表

| 巴利 | 类 | tag | 重定向 | 中文译名 | 解释 | 解释价值 | 词频 | WikiPali |
|---|---|---|---|---|---|---|---|---|
'''

def load_wp(d):
    wp = {}
    for f in sorted(glob.glob(f'{S}/in/{d}/*.txt')):
        for line in open(f, encoding='utf-8'):
            parts = line.rstrip('\n').split(' | ')
            w = parts[0].strip()
            m = re.search(r'WP:(.*)$', line.rstrip('\n'))
            wp[w] = m.group(1).strip() if m else ''
    return wp

SOFT = {}
for _l in open(f'{S}/soft_redirects.tsv', encoding='utf-8'):
    _a, _b = _l.rstrip('\n').split('\t'); SOFT[_a] = _b
rows_by_dict = {}
for d, (fname, title, src) in DICTS.items():
    wp = load_wp(d)
    rows = []
    for f in sorted(glob.glob(f'{S}/out/{d}/*.tsv')):
        for line in open(f, encoding='utf-8'):
            p = line.rstrip('\n').split('\t')
            if len(p) != 5:
                continue
            rows.append(p)
    rows_by_dict[d] = rows
    wcat = {}
    for w, c, *_ in rows:
        wcat.setdefault(w, c)
    cnt = {k: sum(1 for v in wcat.values() if v == k) for k in '01234'}
    out = [HEAD.format(title=title, fname=fname, src=src, nw=len(wcat), nr=len(rows),
                       c0=cnt['0'], c1=cnt['1'], c2=cnt['2'], c3=cnt['3'], c4=cnt['4'])]
    RD = {}
    try:
        for l in open(f'{S}/redirects_{d}.tsv', encoding='utf-8'):
            o, n = l.rstrip('\n').split('\t'); RD.setdefault(n, []).append(o)
    except FileNotFoundError:
        pass
    for i, (w, c, tag, zh, ex) in enumerate(rows):
        w0 = wp.get(w, '')
        wpcol = '' if (not w0 or w0 == zh or tag == '非术语') else w0
        out.append(f'| {esc(w)} | {c} | {esc(tag)} | {esc(SOFT.get(w, ""))} | {esc(zh)} | {esc(ex)} | {val(d, w, tag)} | {fq(w)} | {esc(wpcol)} |\n')
        if w in RD and (i + 1 == len(rows) or rows[i + 1][0] != w):
            tz = next((r[3] for r in rows if r[0] == w and r[2] != '非术语'), zh)
            for o in RD.pop(w):
                out.append(f'| {esc(o)} | {c} |  | {esc(w)} | {esc(tz)} | 异体拼写，见 {esc(w)}。 |  | {fq(o)} |  |\n')
    open(f'{OUT}/{fname}', 'w', encoding='utf-8').write(''.join(out))
    print(fname, len(wcat), 'words', len(rows), 'rows', cnt)

# ---- common terms ----
# per word, per source: list of (cat, tag, redirect, zh, ex)
src_rows = {}
orig = {}
for d, rows in rows_by_dict.items():
    for w, c, tag, zh, ex in rows:
        orig.setdefault(w.lower(), w)
        src_rows.setdefault(w.lower(), {}).setdefault(d, []).append((c, tag, '', zh, ex))

intable = False
for line in open(VINAYA, encoding='utf-8'):
    if line.startswith('| 巴利 |') or line.startswith('| 序号 | 巴利 |'):
        intable = True
        continue
    if not intable or not line.startswith('| ') or line.startswith('|---'):
        if intable and line.startswith('## '):
            break
        continue
    p = [x.strip() for x in line.strip().strip('|').split('|')]
    if p and p[0].isdigit(): p = p[1:]
    if len(p) < 7:
        continue
    w, tag, redir, zh, ex = p[0], p[1], p[2], p[3], p[4]
    c = '1' if not tag else 'x'
    orig[w.lower()] = w
    src_rows.setdefault(w.lower(), {}).setdefault('vinaya', []).append((c, tag, redir, zh, ex))

PRI = ['vinaya', 'bud', 'abhi', 'pn']
NAME = {'vinaya': '律', 'bud': '佛学', 'abhi': '论', 'pn': '专名'}
EXCL = set(open(f'{S}/common_exclude.txt',encoding='utf-8').read().split())
import re as _re
for _l in open('/home/ubuntu/workspace/my-workspace/workspace/glossary/common-terms-exclude.md', encoding='utf-8'):
    _m = _re.match(r'^- (\S+)', _l)
    if _m: EXCL.add(_m.group(1).lower())
common = []
backup = []
import json as _j
HIT = set(); REVIEWED = set()
for _l in open(f'{S}/../../../../../home/ubuntu/workspace/my-workspace/workspace/glossary/snapshots/search.jsonl' if False else '/home/ubuntu/workspace/my-workspace/workspace/glossary/snapshots/search.jsonl', encoding='utf-8'):
    _d = _j.loads(_l); REVIEWED.add(_d['word'].lower())
    if any(v and v.get('count', 0) > 0 for v in _d['search'].values()):
        HIT.add(_d['word'].lower())
PNONLY = set()
for _l in open('/home/ubuntu/workspace/my-workspace/workspace/glossary/snapshots/search_pn.jsonl', encoding='utf-8'):
    _d = _j.loads(_l); REVIEWED.add(_d['word'].lower()); PNONLY.add(_d['word'].lower())
    if any(v and v.get('count', 0) > 0 for v in _d['search'].values()):
        HIT.add(_d['word'].lower())
PNV = {}
try:
    for _l in open(f'{S}/pn_verdict.tsv', encoding='utf-8'):
        _p = _l.rstrip('\n').split('\t')
        if len(_p) >= 2: PNV[_p[0].lower()] = (_p[1], _p[2] if len(_p) > 2 else '')
except FileNotFoundError:
    pass
STRICT = {}
SPASS = set()
for _f in glob.glob(f'{S}/strict_*.tsv'):
    for _l in open(_f, encoding='utf-8'):
        _p = _l.rstrip('\n').split('\t')
        if _p[0] == 'FAIL' and len(_p) > 1: STRICT[_p[1].lower()] = _p[2] if len(_p) > 2 else ''
        if _p[0] == 'PASS' and len(_p) > 1: SPASS.add(_p[1].lower())
FLAG = {}
for _l in open(f'{S}/rev_notes.tsv', encoding='utf-8'):
    _p = _l.rstrip('\n').split('\t')
    if _p[0] in ('VINAYA', 'VROW'): FLAG[_p[1].lower()] = '律藏表待定'
    elif _p[0] == 'ASK': FLAG[_p[1].lower()] = '复核待定'
for _f in glob.glob(f'{S}/spellfix_*.tsv'):
    if 'applied' in _f: continue
    for _l in open(_f, encoding='utf-8'):
        if _l.startswith('ASK'): FLAG[_l.split('\t')[1].lower()] = '拼写待定'
SOFTL = set(k.lower() for k in SOFT)
_REN = [(_l.split('\t')[2].lower(), _l.split('\t')[3].strip().lower()) for _l in open(f'{S}/space_rename.tsv', encoding='utf-8') if _l.startswith('REN')]
for _o, _n in _REN:
    for _st in (HIT, REVIEWED, PNONLY, SPASS):
        if _o in _st: _st.add(_n)
    for _dc in (PNV, STRICT, FLAG):
        if _o in _dc and _n not in _dc: _dc[_n] = _dc[_o]
for w, by in src_rows.items():
    if w in EXCL or w in SOFTL:
        continue
    ok = all(len(rs) == 1 and rs[0][0] == '1' and not rs[0][1] and not rs[0][2]
             for rs in by.values())
    if not ok:
        continue
    srcs = [s for s in PRI if s in by]
    c, tag, redir, zh, ex = by[srcs[0]][0]
    vv = val(srcs[0], orig.get(w, w), tag)
    zh = zh.replace('⚠', '').strip()
    ex = ex.replace('⚠', '').strip()
    f = fq(w)
    why = []
    if not isinstance(f, int) or f <= 0:
        continue  # 语料未见：两表都不收
    if w not in HIT and w not in SPASS and w not in STRICT:
        if w in REVIEWED:
            continue  # 有词频但检索无例句：两表都不收
        why.append('未经语料复核')
    elif w in PNONLY and w not in PNV and w not in SPASS and w not in STRICT:
        why.append('未经语料复核')
    if w in PNV and PNV[w][0] != 'COMMON':
        why.append(PNV[w][1] or '复核存疑')
    if w in FLAG:
        why.append(FLAG[w])
    if w in STRICT:
        why.append('严审未通过：' + STRICT[w])
    row = (f if isinstance(f, int) else -1, w, zh, ex, vv, '、'.join(NAME[s] for s in srcs))
    (backup if why else common).append(row + ('；'.join(why),))
common.sort(key=lambda r: (-r[0], r[1]))
backup.sort(key=lambda r: (-r[0], r[1]))

CH = f'''# 公共领域术语表（common-terms）

> 放在经、律、论任何地方都是术语、且没有歧义的词（跨领域第 1 类），按词频降序。译文中命中即写 `[[巴利词]]`，不必看语境。分类规则见 [`README.md`](README.md)「术语四分类」。

## 体例

- 来源：[`vinaya-terms.md`](vinaya-terms.md)、[`abhi-terms.md`](abhi-terms.md)、[`buddhist-terms.md`](buddhist-terms.md)、[`proper-names.md`](proper-names.md)。由 claude-opus-5-5 整理，2026-12-27。共 {len(common)} 条。
- 入选条件：①该词在**收录它的每一张表里**都只有一行、类为 1（律藏表为 tag 空且非重定向行）；②经 WikiPali 语料检索复核（经、律、论各取例句，快照见 [`snapshots/search.jsonl`](snapshots/search.jsonl)），确认任何位置都是术语、无歧义；③复核中无待定事项。只满足①的词放在 [`common-terms-candidates.md`](common-terms-candidates.md)。任一表里有 tag、有非术语行或是异写重定向的，都不收。律藏表 tag 空只表示律中无歧义，其中器物、饮食、身体残疾等在经论里是普通词的（如鞋、斧、粥、池塘）另行剔除。
- 同词多表译名不同时，按 律 → 佛学 → 论 → 专名 的顺序取第一张表的译名与解释；「来源」列列出收录它的全部表。
- 词频：WikiPali `GET /v2/case` 同算法（首选词根全部词形的词次合计）；无数据的排在最后。
- 解释价值：「低」＝一般读者看得懂，无需解释；「中」＝常听说但需一句话说明（专名默认为中）；「高」＝佛教专门概念，不解释看不懂。非术语行不评。由 claude-opus-5-5 评定，用户尚未确认。取自译名与解释所来自的那张表。

## 术语表

| 巴利 | 中文译名 | 解释 | 解释价值 | 词频 | 来源 |
|---|---|---|---|---|---|
'''
out = [CH]
for f, w, zh, ex, vv, s, _w in common:
    out.append(f'| {esc(w)} | {esc(zh)} | {esc(ex)} | {vv} | {f if f >= 0 else ""} | {s} |\n')
open(f'{OUT}/common-terms.md', 'w', encoding='utf-8').write(''.join(out))
print('common-terms.md', len(common))
BH = f'''# 备选公共术语表（common-terms-candidates）

> 结构上符合公共表条件（收录它的每张表里都只有一行、类为 1），但**未能用语料确认**「在三藏任何位置都是术语、且无歧义」的词。确认后可移入 [`common-terms.md`](common-terms.md)。规则见 [`README.md`](README.md)「术语四分类」。

## 体例

- 由 claude-opus-5-5 整理，2026-12-27。共 {len(backup)} 条，按词频降序。
- 「待确认原因」：
  - 所有词都经过 WikiPali 语料检索复核（快照见 [`snapshots/`](snapshots/)）；语料中查不到、或检索无例句的词两张公共表都不收；
  - 复核存疑：语料例句显示可能与普通词同形、或有不同所指需不同译名，需人工确认；
  - 严审未通过：按「任何位置都是术语且无歧义」逐词复审，例句中有普通用法或歧义（原因写在后面）；
  - 律藏表待定 / 复核待定 / 拼写待定：复核中提出了律藏表修改建议、拿不准或拼写存疑的词，见 [`snapshots/review-pending.md`](snapshots/review-pending.md)。
- 其余列同公共表。

## 术语表

| 巴利 | 中文译名 | 解释 | 解释价值 | 词频 | 来源 | 待确认原因 |
|---|---|---|---|---|---|---|
'''
out = [BH]
for f, w, zh, ex, vv, s, why in backup:
    out.append(f'| {esc(w)} | {esc(zh)} | {esc(ex)} | {vv} | {f if f >= 0 else ""} | {s} | {why} |\n')
open(f'{OUT}/common-terms-candidates.md', 'w', encoding='utf-8').write(''.join(out))
print('common-terms-candidates.md', len(backup))
