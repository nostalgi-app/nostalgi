import io, sys, os, hashlib, urllib.request
URL = 'https://raw.githubusercontent.com/nostalgi-app/nostalgi/main/focus-feed-icon-round-512-73d4b6f2.png'
WANT = '7450a7b12174ffdc72d900731589082dd70af8f03d55c48d9f5b1e7e0f7b0686'
b = urllib.request.urlopen(URL).read()
assert hashlib.sha256(b).hexdigest() == WANT, 'icon sha mismatch ' + hashlib.sha256(b).hexdigest()
OLDRULE = '  .also-card img { width: 44px; height: 44px; border-radius: 12px; display: block; }'
NEWRULE = '  .also-card img { width: 44px; height: 44px; border-radius: 22.5%; display: block; }'
for d in sys.argv[1:]:
    p = os.path.join(d, 'focus-feed.png')
    io.open(p, 'wb').write(b)
    assert hashlib.sha256(io.open(p, 'rb').read()).hexdigest() == WANT, d + ' icon write'
    ip = os.path.join(d, 'index.html')
    s = io.open(ip, encoding='utf-8').read()
    if NEWRULE in s:
        print('ALREADY ' + ip)
    else:
        assert s.count(OLDRULE) == 1, ip + ' rule ' + str(s.count(OLDRULE))
        s = s.replace(OLDRULE, NEWRULE, 1)
        io.open(ip, 'w', encoding='utf-8').write(s)
    t = io.open(ip, encoding='utf-8').read()
    assert t.count(NEWRULE) == 1, ip + ' newrule'
    assert t.count('id="v"') == 1, ip + ' idv'
    assert t.count('focus-feed.png') == 1, ip + ' png'
    assert t.count('wa.me/201148131395') == 1, ip + ' card'
    print('OK ' + d + ' icon=' + str(len(b)) + ' html=' + str(len(t)))
