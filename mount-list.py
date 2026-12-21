#!/usr/bin/env python3
"""Decode Linux mount paths and list read-only filesystems"""
import argparse
import re
import sys
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--readonly',action='store_true')
args = parser.parse_args()
for line in sys.stdin:
    parts = line.split()
    if len(parts)<4:
        continue
    device, path, fs, opts = parts[:4]
    ro = 'ro' in opts.split(',')
    if args.readonly and not ro:
        continue
    path = re.sub(r'\\(040|011|134)',lambda m: chr(int(m[1],8)),path)
    print('ro' if ro else 'rw',fs,path)
