import os
import sys

SUPPORTED = (
    '.blogs.com',
    '.typepad.com',
    '.typepad.co.uk',
    '.typepad.fi',
    '.typepad.fr',
    '.typepad.jp',
    '.weblogs.jp'
)


def main(filepath: str):
    temp = filepath+'_new.txt'
    with open(filepath, 'r') as fin, \
        open(temp, 'w') as fout:
        count = 0
        for i, line in enumerate(fin):
            line = line.strip()
            for ending in SUPPORTED:
                if line.endswith(ending):
                    break
            else:
                continue
            count += 1
            fout.write(line+'\n')
    print(i, count, count/i)
    os.rename(filepath, filepath+'.old')
    os.rename(temp, filepath)

if __name__ == '__main__':
    for filepath in sys.argv[1:]:
        main(filepath)

