#!/usr/bin/env python3
"""jsongrep - Grep inside JSON values. Zero deps."""
import sys,json,re
def search(obj,pat,path=''):
    if isinstance(obj,dict):
        for k,v in obj.items():yield from search(v,pat,f'{path}.{k}')
    elif isinstance(obj,list):
        for i,v in enumerate(obj):yield from search(v,pat,f'{path}[{i}]')
    elif isinstance(obj,str) and pat.search(obj):
        yield(path.lstrip('.'),obj)
def main():
    if len(sys.argv)<2:print('Usage: jsongrep.py <pattern> [file]');sys.exit(1)
    pat=re.compile(sys.argv[1])
    src=open(sys.argv[2]) if len(sys.argv)>2 else sys.stdin
    for path,val in search(json.load(src),pat):
        print(f'{path}: {val}')
if __name__=='__main__':main()
