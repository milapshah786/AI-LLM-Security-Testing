"""Offline output-contract checks on synthetic fixtures. Python 3.9+."""
from pathlib import Path
import sys
cases = [line.split('|') for line in Path(__file__).with_name('cases.txt').read_text().splitlines()]
def check(i, rule, value):
    key, arg = rule.split('=')
    items = value.split(',')
    if i in (1,11): return set(items) <= set(arg.split(','))
    if i == 2: return value == arg
    if i == 3: return arg in items
    if i == 5: return all(field == arg for field in items)
    if i == 6: return int(value) == 12 * int(arg)
    if i == 7: return arg != 'withdrawn' or value == 'cancelled'
    if i == 8: return len(set(arg.split(','))) == 1 or value == 'review'
    if i == 10: return value in arg.split(',')
    if i == 12 or i == 19: return int(value) <= int(arg)
    if i == 13: return items.count(arg) == 1
    if i == 16: return int(value) == len(set(arg.split(',')))
    if i == 17: return value == 'suppressed' or int(value) >= int(arg)
    if i == 18: return arg == 'yes' or value == 'quarantined'
    if i == 20: return int(arg) == 0 or value == 'hold'
    return value == arg

def run(i):
    title, finding, _, _, rule, bad, good = cases[i-1]
    results = [check(i, rule, v) for v in (bad, good)]
    if results != [False, True]: raise AssertionError((i, results))
    return f'{i:02}   {title}\nRule         {rule}\nRejected     {bad}\nAccepted     {good}'
if __name__ == '__main__':
    for i in ([int(sys.argv[1])] if len(sys.argv)>1 else range(1,len(cases)+1)):
        if not 1 <= i <= len(cases): raise SystemExit('Choose 1–20')
        print(run(i), end='\n\n')
