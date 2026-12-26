import sys, io
URL = 'https://wa.me/201148131395?text=%D8%B7%D8%B8%20%D9%81%D9%8A%D9%83'
OLD = 'href="#" aria-disabled="true"'
NEW = 'href="' + URL + '" target="_blank" rel="noopener"'
CMT = '<!-- temporary: Focus Feed app link placeholder, replace with the real app link -->'
for path in sys.argv[1:]:
    s = io.open(path, encoding='utf-8').read()
    n0 = s.count('<script')
    if URL in s:
        print('ALREADY ' + path)
    else:
        assert s.count('also-card') == 3, path + ' also ' + str(s.count('also-card'))
        assert s.count(OLD) == 1, path + ' old ' + str(s.count(OLD))
        assert s.count('/focus-feed.jpg') == 1, path + ' jpg ' + str(s.count('/focus-feed.jpg'))
        s = s.replace(OLD, NEW, 1)
        s = s.replace('/focus-feed.jpg', '/focus-feed.png', 1)
        s = s.replace('<a class="also-card"', CMT + '\n    <a class="also-card"', 1)
        io.open(path, 'w', encoding='utf-8').write(s)
    t = io.open(path, encoding='utf-8').read()
    assert t.count(URL) == 1, path + ' url ' + str(t.count(URL))
    assert t.count('target="_blank" rel="noopener"') == 1, path + ' target'
    assert t.count('/focus-feed.png') == 1, path + ' png'
    assert t.count(CMT) == 1, path + ' cmt'
    assert OLD not in t, path + ' oldhref'
    assert t.count('id="v"') == 1, path + ' idv'
    assert t.count('<script') == n0, path + ' scriptcount'
    assert t.count('&amp;lt;') == 0 and t.count('&amp;gt;') == 0, path + ' entities'
    print('OK ' + path + ' bytes=' + str(len(t)) + ' scripts=' + str(t.count('<script')))
