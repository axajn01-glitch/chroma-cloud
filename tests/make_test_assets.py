#!/usr/bin/env python3
"""Generate synthetic inputs for CHROMA CLOUD; Python standard library only."""
import json
import struct
import zlib
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'generated'
OUT.mkdir(parents=True, exist_ok=True)

def png_chunk(name, payload):
    return struct.pack('>I', len(payload)) + name + payload + struct.pack('>I', zlib.crc32(name + payload))

def make_png():
    width = height = 4
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        for x in range(width):
            raw.extend((40 + x * 65, 25 + y * 70, 90 + (x + y) * 15, 0 if (x, y) == (3, 3) else 255))
    png = b'\x89PNG\r\n\x1a\n'
    png += png_chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, 8, 6, 0, 0, 0))
    png += png_chunk(b'IDAT', zlib.compress(bytes(raw)))
    png += png_chunk(b'IEND', b'')
    path = OUT / 'test_color_rgba.png'
    path.write_bytes(png)
    return path

def align4(v):
    return v + (b'\0' * (-len(v) % 4))

def make_glb():
    pos = [(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
           (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]
    color = [(1, 0, 0), (0.9, 0.4, 0), (1, 1, 0), (0, 1, 0),
             (0, 0, 1), (0.6, 0, 1), (1, 0.2, 0.8), (0, 1, 1)]
    faces = [(4,5,6),(4,6,7), (0,3,2),(0,2,1),
             (0,1,5),(0,5,4), (3,7,6),(3,6,2),
             (0,4,7),(0,7,3), (1,2,6),(1,6,5)]
    a = struct.pack('<24f', *(c for point in pos for c in point))
    b = struct.pack('<24f', *(c for rgb in color for c in rgb))
    c = struct.pack('<36H', *(v for tri in faces for v in tri))
    buffer = a + b + c
    g = {
        'asset': {'version': '2.0', 'generator': 'chroma-cloud-test-assets'},
        'scene': 0, 'scenes': [{'nodes': [0]}], 'nodes': [{'mesh': 0}],
        'meshes': [{'primitives': [{'attributes': {'POSITION': 0, 'COLOR_0': 1}, 'indices': 2, 'material': 0}]}],
        'materials': [{'pbrMetallicRoughness': {'baseColorFactor': [1, 1, 1, 1], 'metallicFactor': 0}}],
        'buffers': [{'byteLength': len(buffer)}],
        'bufferViews': [
            {'buffer': 0, 'byteOffset': 0, 'byteLength': len(a)},
            {'buffer': 0, 'byteOffset': len(a), 'byteLength': len(b)},
            {'buffer': 0, 'byteOffset': len(a)+len(b), 'byteLength': len(c)}],
        'accessors': [
            {'bufferView': 0, 'componentType': 5126, 'count': 8, 'type': 'VEC3', 'min': [-1]*3, 'max':[1]*3},
            {'bufferView': 1, 'componentType': 5126, 'count': 8, 'type': 'VEC3'},
            {'bufferView': 2, 'componentType': 5123, 'count': 36, 'type': 'SCALAR'}]
    }
    jb = json.dumps(g, ensure_ascii=True, separators=(',', ':')).encode('utf-8')
    json_chunk = jb + b' ' * (-len(jb) % 4)
    bin_chunk = align4(buffer)
    total = 12 + 8 + len(json_chunk) + 8 + len(bin_chunk)
    glb = struct.pack('<III', 0x46546C67, 2, total)
    glb += struct.pack('<II', len(json_chunk), 0x4E4F534A) + json_chunk
    glb += struct.pack('<II', len(bin_chunk), 0x004E4942) + bin_chunk
    path = OUT / 'test_color_cube.glb'
    path.write_bytes(glb)
    return path

if __name__ == '__main__':
    for f in [make_png(), make_glb()]:
        print(f)
