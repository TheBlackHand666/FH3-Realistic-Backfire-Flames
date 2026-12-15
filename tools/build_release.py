"""Build the mod's mediaoverride folder from YOUR OWN vanilla FH3 (Xbox build via Azimuth) files.
Usage: python build_release.py "<...>\\Mount" <out_dir> [atlas.swatchbin]
Every patched word is checked against the expected vanilla value first; a mismatch aborts."""
import json, os, re, sys, zipfile, shutil
mount, out = sys.argv[1], sys.argv[2]
atlas = sys.argv[3] if len(sys.argv) > 3 else None
P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "patches.json")))
z = zipfile.ZipFile(os.path.join(mount, "media", "Particles.zip"))

def vanilla(rel):
    if rel.startswith("Particles/"):
        return z.read(rel[len("Particles/"):])
    return open(os.path.join(mount, "media", rel), "rb").read()

def write(rel, data):
    p = os.path.join(out, "mediaoverride", *rel.split("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "wb").write(data); print("wrote", rel, len(data))

for rel, edits in P.items():
    b = bytearray(vanilla(rel))
    for off, old, new in edits:
        if b[off:off+4].hex() != old:
            sys.exit("ABORT: %s @%d is %s, expected vanilla %s (different game version or already modded file?)" % (rel, off, b[off:off+4].hex(), old))
        b[off:off+4] = bytes.fromhex(new)
    write(rel, bytes(b))

# flame length (game side) + no wheel blur, in GlobalCarAttributes.xml
rel = "cars/_library/GlobalCarAttributes.xml"
x = vanilla(rel).decode("ascii")
x, n1 = re.subn(r'BackfireMinRandTime="[^"]*" BackfireMaxRandTime="[^"]*"', 'BackfireMinRandTime="600.000000" BackfireMaxRandTime="600.000000"', x)
x, n2 = re.subn(r'<BlurRim GeomBlendStart="[^"]*" GeomBlendEnd="[^"]*" MaxRPM="[^"]*"/>', '<BlurRim GeomBlendStart="1.000000" GeomBlendEnd="1.000000" MaxRPM="1000000.000000"/>', x)
assert n1 == 1 and n2 == 1, (n1, n2)
write(rel, x.encode("ascii"))

if atlas:
    write("Particles/Textures/fire/Swatches/FIRE_Single_Frames_DIFF_909d0b21-c9ed-459f-854c-aecbfe2b9752.swatchbin", open(atlas, "rb").read())
