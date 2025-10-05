import re
import sys

import zstandard


def main(filepath: str):
    print('Processing', filepath)
    with (zstandard.open if filepath.endswith('.zst') else open)(filepath, 'r') as fin, \
        open(filepath+'_items.txt', 'w') as fout:
        items = set()
        for line in fin:
            line = line.strip()
            if len(line) == 0:
                continue
            if re.search(r'^[0-9a-zA-Z\.\-_]+$', line):
                items.add(line)
            else:
                for s in re.findall('https?://([^/]+)', line):
                    items.add(s)
        print(len(items))
        items |= {
            item.split('.', 1)[1]
            for item in items
            if item.startswith('www.')
        }
        print(len(items))
        extra = set()
        for item in items:
            rest = []
            s = item
            while True:
                if '.' not in s:
                    break
                a, b = s.rsplit('.', 1)
                if len(b) < 4:
                    s = a
                    rest = [b] + rest
                else:
                    break
            s = '.'.join(s.split('.')[-2:]+rest)
            extra.add(s)
        items |= extra
        print(len(items))
        items = {
            s.rsplit('.', 2)[0] if s.endswith('.typepad.com') else s
            for s in items
        }
        fout.write('\n'.join(['blog:'+s for s in sorted(items)])+'\n')

if __name__ == '__main__':
    for filepath in sys.argv[1:]:
        main(filepath)

