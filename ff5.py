import sys, io
AR = '<h3>جرب كمان</h3>'
EN = '<h3>wanna be cool? try this</h3>'
NEWRULE = '  .also h3 { font-size: 17px; margin: 0 0 10px; direction: ltr; text-align: left; color: var(--ink); letter-spacing: .2px; }'
for path in sys.argv[1:]:
    s = io.open(path, encoding='utf-8').read()
    assert s.count(AR) == 1, path + ' arabic heading ' + str(s.count(AR))
    lines = s.split('\n')
    idx = [i for i, l in enumerate(lines) if l.strip().startswith('.also h3 {')]
    assert len(idx) == 1, path + ' rule count ' + str(len(idx))
    lines[idx[0]] = NEWRULE
    s = '\n'.join(lines).replace(AR, EN, 1)
    io.open(path, 'w', encoding='utf-8').write(s)
    t = io.open(path, encoding='utf-8').read()
    assert t.count(EN) == 1, path + ' en'
    assert 'جرب كمان' not in t, path + ' arabic left'
    rule = [l for l in t.split('\n') if l.strip().startswith('.also h3 {')][0]
    assert 'direction: ltr; text-align: left' in rule, path + ' rule'
    assert t.count('id="v"') == 1, path + ' idv'
    assert t.count('focus-feed') >= 1 and t.count('wa.me') == 1, path + ' card'
    assert t.count('&amp;lt;') == 0, path + ' entities'
    print('OK ' + path + ' bytes=' + str(len(t)))
