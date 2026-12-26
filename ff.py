import sys, io
frag = io.open('/tmp/ff.html', encoding='utf-8').read()
css, sect = frag.split('@@@')
css = css.strip(); sect = sect.strip()
assert css.startswith('<style>') and css.endswith('</style>'), 'css shape'
assert '<section class="also">' in sect and 'focus-feed.jpg' in sect, 'sect shape'
assert 'جرب كمان' in sect, 'heading missing'
for path in sys.argv[1:]:
    s = io.open(path, encoding='utf-8').read()
    assert s.count('id="v"') == 1, path + ': id=v count ' + str(s.count('id="v"'))
    assert 'also-card' not in s, path + ': already inserted'
    assert '&amp;lt;' not in s and '&amp;gt;' not in s, path + ': stray entity text'
    assert s.count('</style>') == 1, path + ': style count'
    assert s.count('<div class="band"></div>') == 1, path + ': band anchor'
    s = s.replace('</style>', css + '\n</style>', 1)
    s = s.replace('<div class="band"></div>', sect + '\n  <div class="band"></div>', 1)
    io.open(path, 'w', encoding='utf-8').write(s)
    t = io.open(path, encoding='utf-8').read()
    assert t.count('id="v"') == 1, path + ': post id=v'
    assert t.count('also-card') == 3, path + ': post also-card ' + str(t.count('also-card'))
    assert t.count('focus-feed.jpg') == 1, path + ': post img'
    assert t.count('جرب كمان') == 1, path + ': post heading'
    assert t.count('</style>') == 2, path + ': post style'
    i = t.find('<script>')
    j = t.find('</script>', i)
    assert i > 0 and j > i, path + ': script block'
    print('OK ' + path + ' bytes=' + str(len(t)))
