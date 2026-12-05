#!/usr/bin/env python3
"""Validate CHROMA CLOUD ASCII/Binary PLY and XYZRGB output (stdlib only)."""
import argparse
import math
import struct
from pathlib import Path

FIELDS = ('x', 'y', 'z', 'red', 'green', 'blue')

def parse_point(tokens):
    if len(tokens) != 6:
        raise ValueError(f'expected 6 values, got {len(tokens)}')
    xyz = [float(v) for v in tokens[:3]]
    rgb = [int(v) for v in tokens[3:]]
    if not all(math.isfinite(v) for v in xyz):
        raise ValueError('NaN or infinite position')
    if not all(0 <= v <= 255 for v in rgb):
        raise ValueError('color channel outside [0,255]')
    return xyz, rgb

def validate(path):
    with open(path, 'rb') as f:
        if path.suffix.lower() != '.ply':
            lines = f.read().decode('utf-8-sig').splitlines()
            if lines and lines[0].strip() == 'x y z red green blue':
                lines = lines[1:]
            count = 0
            for line in lines:
                if line.strip():
                    parse_point(line.split()); count += 1
            if count < 1: raise ValueError('no points')
            return f'XYZRGB: validated {count:,} points'

        assert f.readline().strip() == b'ply', 'missing PLY magic'
        fmt = None; count = None; props=[]; current = None
        while True:
            line = f.readline()
            if not line: raise ValueError('missing end_header')
            line = line.decode('ascii').strip()
            if line == 'end_header': break
            parts = line.split()
            if not parts: continue
            if parts[0] == 'format': fmt=parts[1]
            if parts[:2] == ['element', 'vertex']:
                count=int(parts[2]); current='vertex'
            elif parts[0] == 'element': current=parts[1]
            elif parts[0] == 'property' and current == 'vertex':
                props.append((parts[1], parts[2]))
        assert props == list(zip(['float']*3+['uchar']*3, FIELDS)), f'unexpected schema: {props}'
        if count is None or count < 1: raise ValueError('invalid vertex count')
        if fmt == 'binary_little_endian':
            payload = f.read()
            if len(payload) != count*15:
                raise ValueError(f'binary payload size {len(payload)} != {count*15}')
            for i in range(count):
                record=struct.unpack_from('<3f3B',payload,i*15)
                if not all(math.isfinite(v) for v in record[:3]):
                    raise ValueError(f'invalid xyz at index {i}')
        elif fmt == 'ascii':
            for i in range(count):
                line = f.readline()
                if not line: raise ValueError(f'expected {count} points, only got {i}')
                parse_point(line.split())
            if f.read().strip(): raise ValueError('extra data after vertex records')
        else:
            raise ValueError(f'unsupported PLY format: {fmt}')
        return f'PLY {fmt}: validated {count:,} points and XYZ + RGB fields'

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('file', type=Path)
    args = ap.parse_args()
    print(validate(args.file))
