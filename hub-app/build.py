#!/usr/bin/env python3
"""Thaniya Hub 앱(내려받는 파일) 만들기

  python hub-app/build.py

hub-app/app.html 에 thaniya-root.js 와 프로그램 아이콘을 그대로 넣어
downloads/Thaniya-Hub.html 한 파일로 만들어요. (인터넷 없이도 열리도록)
thaniya-root.js 나 app.html 을 고쳤다면 다시 실행해 주세요.
"""
import base64, io, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def data_uri(path, size=128):
    try:
        from PIL import Image  # 있으면 작게 줄여서 넣어요
        im = Image.open(path).convert('RGBA')
        im.thumbnail((size, size), Image.NEAREST if 'pixel' in path else Image.LANCZOS)
        buf = io.BytesIO(); im.save(buf, 'PNG', optimize=True)
        raw, mime = buf.getvalue(), 'image/png'
    except ImportError:
        raw = open(path, 'rb').read()
        mime = 'image/webp' if path.endswith('.webp') else 'image/png'
    return 'data:%s;base64,%s' % (mime, base64.b64encode(raw).decode())

def main():
    src = open(os.path.join(ROOT, 'hub-app', 'app.html'), encoding='utf-8').read()
    root_js = open(os.path.join(ROOT, 'thaniya-root.js'), encoding='utf-8').read()
    icons = {
        'pixel': 'assets/pixel-meow-icon.png',
        'anim': 'assets/program-thaniya-animation.webp',
        'engine': 'assets/thaniya-engine-icon.webp',
        'sound': 'assets/thaniya-soundlab.png',
        'hub': 'assets/favicon-96x96.png',
    }
    out = src.replace('__ROOT_JS__', root_js.replace('</script', '<\\/script'))
    for k, p in icons.items():
        out = out.replace('__ICON_%s__' % k, data_uri(os.path.join(ROOT, p), 64 if k == 'hub' else 128))
    os.makedirs(os.path.join(ROOT, 'downloads'), exist_ok=True)
    dst = os.path.join(ROOT, 'downloads', 'Thaniya-Hub.html')
    open(dst, 'w', encoding='utf-8').write(out)
    print('만들었어요:', dst, '(%d KB)' % (len(out.encode()) // 1024))

if __name__ == '__main__':
    sys.exit(main())
