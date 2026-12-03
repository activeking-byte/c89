#!/usr/bin/env python3
import re, os, glob, json, html, sys
R = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(R, '..', 'code')

KW = set("""auto break case char const continue default do double else enum extern float for goto
if int long register return short signed sizeof static struct switch typedef union unsigned void
volatile while""".split())
LIB = set("""printf scanf fprintf fscanf fopen fclose fread fwrite fgetc fputc fgets fputs fseek ftell
rewind feof ferror malloc free strlen strcpy strcmp strcat strstr sprintf sscanf NULL EOF FILE SEEK_SET
SEEK_END SEEK_CUR stdin stdout stderr getchar putchar""".split())
TOK = re.compile(r'(?P<com>/\*.*?\*/)|(?P<pre>^[ \t]*#[^\n]*)|(?P<str>"(?:\\.|[^"\\])*")|'
                 r"(?P<chr>'(?:\\.|[^'\\])')|(?P<num>\b\d+(?:\.\d+)?[fF]?\b)|(?P<id>[A-Za-z_]\w*)", re.S | re.M)

def hl(src):
    out, pos = [], 0
    for m in TOK.finditer(src):
        out.append(html.escape(src[pos:m.start()]))
        t, k = m.group(0), m.lastgroup
        e = html.escape(t)
        if k == 'id':
            if t in KW: e = '<span class="k_">%s</span>' % e
            elif t in LIB: e = '<span class="l_">%s</span>' % e
            elif re.match(r'[A-Z][A-Z0-9_]+$', t): e = '<span class="m_">%s</span>' % e
        else:
            e = '<span class="%s_">%s</span>' % ({'com': 'c', 'pre': 'p', 'str': 's', 'chr': 's', 'num': 'n'}[k], e)
        out.append(e)
        pos = m.end()
    out.append(html.escape(src[pos:]))
    return ''.join(out)

_cache = {}
def snippet(fname, name):
    if fname not in _cache:
        _cache[fname] = open(os.path.join(CODE, fname), encoding='utf-8').read()
    m = re.search(r'/\*@snip %s\*/\n(.*?)/\*@end\*/' % re.escape(name), _cache[fname], re.S)
    if not m: sys.exit('snippet mancante %s#%s' % (fname, name))
    return re.sub(r'[ \t]*/\*@(snip \w+|end)\*/\n?', '', m.group(1)).rstrip()

def code_block(m):
    fname, name = m.group(1).split('#')
    cap = m.group(2) or ''
    return ('<figure class="code"><figcaption><span>%s</span><span>%s</span></figcaption><pre><code>%s</code></pre></figure>'
            % (html.escape(cap), html.escape(fname), hl(snippet(fname, name))))

def inline_c(m):
    return '<figure class="code"><pre><code>%s</code></pre></figure>' % hl(html.unescape(m.group(1)).strip('\n'))

used = set()
def trace_block(m):
    name, title, notes = m.group(1), m.group(2) or '', m.group(3) or '{}'
    json.loads(notes)
    used.add(name)
    return '<div class="trace" data-t="%s" data-title="%s"><script type="application/json">%s</script></div>' % (
        name, html.escape(title), notes)

def main():
    tpl = open(os.path.join(R, 'template.html'), encoding='utf-8').read()
    metas, parts = [], []
    for f in sorted(glob.glob(os.path.join(R, 'ch', '*.html'))):
        s = open(f, encoding='utf-8').read()
        mm = re.match(r'<!--meta (.*?)-->\n', s, re.S)
        meta = json.loads(mm.group(1)); body = s[mm.end():]
        exf = os.path.join(R, 'ex', os.path.basename(f))
        if os.path.exists(exf):
            fr = open(exf, encoding='utf-8').read()
            a = body.find('<h2>Esercizi</h2>')
            b = body.find('<div class="sum">')
            if b < 0:
                sys.exit('sintesi non trovata in ' + f)
            if a < 0 or a > b:
                a = b
            body = body[:a] + fr + '\n' + body[b:]
        body = re.sub(r'<!--code:([\w./]+#\w+)(?:\|(.*?))?-->', code_block, body)
        body = re.sub(r'<pre class="c">(.*?)</pre>', inline_c, body, flags=re.S)
        body = re.sub(r'<!--trace:(\w+)(?:\|(.*?))?(?:\|(\{.*?\}))?-->', trace_block, body, flags=re.S)
        metas.append(meta)
        parts.append('<template id="L-%s">%s</template>' % (meta['id'], body))
    ids = {m['id'] for m in metas}
    for m in metas:
        for r in m['req']:
            if r not in ids: sys.exit('prerequisito sconosciuto %s in %s' % (r, m['id']))
    traces = {}
    for name in sorted(used):
        d = json.load(open(os.path.join(R, 'tr', name + '.c.json')))
        lines = hl(d['src'].rstrip('\n')).split('\n')
        traces[name] = {'lines': lines, 'in': d['in'], 'steps': d['steps']}
    out = (tpl.replace('{{LESSONS}}', '\n'.join(parts))
              .replace('{{META}}', json.dumps(metas, ensure_ascii=False))
              .replace('{{TRACES}}', json.dumps(traces, separators=(',', ':')).replace('</', '<\\/')))
    open(os.path.join(R, '..', 'dist', 'C89_piramide.html'), 'w', encoding='utf-8').write(out)
    print('ok', len(out), 'byte,', len(metas), 'lezioni,', len(traces), 'tracce')

main()
