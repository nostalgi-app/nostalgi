import sys, io
OLDRULE = '  .also-card img { width: 44px; height: 44px; border-radius: 12px; display: block; }'
NEWRULE = '  .also-card img { width: 44px; height: 44px; border-radius: 22.5%; display: block; }'
for path in sys.argv[1:]:
    s = io.open(path, encoding='utf-8').read()
    if NEWRULE in s:
        print('ALREADY ' + path)
    else:
        assert s.count(OLDRULE) == 1, path + ' rule ' + str(s.count(OLDRULE))
        s = s.replace(OLDRULE, NEWRULE, 1)
        io.open(path, 'w', encoding='utf-8').write(s)
    t = io.open(path, encoding='utf-8').read()
    assert t.count(NEWRULE) == 1, path + ' newrule'
    assert 'border-radius: 12px' not in t.split('.also-card img')[1][:200], path + ' oldradius'
    assert t.count('id="v"') == 1, path + ' idv'
    assert t.count('focus-feed.png') == 1, path + ' png'
    assert t.count('wa.me/201148131395') == 1, path + ' card'
    print('OK ' + path + ' bytes=' + str(len(t)))
