#!/usr/bin/env python3
"""Automated static/graph reachability & asset-resolution QA for Holo Christmas VN."""
import glob
import os
import re
import sys

ROOT = "/workspace/projects/holo-xmas-vn/game"
SCRIPTS = [os.path.join(ROOT, "script.rpy")] + sorted(glob.glob(os.path.join(ROOT, "script", "*.rpy")))
IMAGES_RPY = open(os.path.join(ROOT, "images.rpy")).read()
AUDIO_RPY = open(os.path.join(ROOT, "audio.rpy")).read()
GALLERIES_RPY = open(os.path.join(ROOT, "galleries.rpy")).read()

labels = {}
cur_label = None
all_shows = set()
all_scenes = set()
all_plays = set()
ending_unlocks = {}
cg_unlocks = {}

for path in SCRIPTS:
    for raw in open(path):
        l = raw.strip()
        if not l or l.startswith("#"):
            continue
        m = re.match(r"^label\s+([a-zA-Z0-9_]+)\s*:", l)
        if m:
            cur_label = m.group(1)
            labels.setdefault(cur_label, {"file": os.path.basename(path), "edges": set(), "endings": set(), "cgs": set()})
            continue
        if cur_label is None:
            continue
        jm = re.match(r"^(?:jump|call)\s+([a-zA-Z0-9_]+)", l)
        if jm:
            labels[cur_label]["edges"].add(jm.group(1))
        for em in re.findall(r'unlock_ending\(\s*["\']([^"\']+)["\']\s*\)', l):
            labels[cur_label]["endings"].add(em)
            ending_unlocks.setdefault(em, set()).add(cur_label)
        for cm in re.findall(r'unlock_cg\(\s*["\']([^"\']+)["\']\s*\)', l):
            labels[cur_label]["cgs"].add(cm)
            cg_unlocks.setdefault(cm, set()).add(cur_label)
        sm = re.match(r"^show\s+([^:]+?)(?:\s+(?:with|at)\s+.*)?$", l)
        if sm:
            all_shows.add(sm.group(1).strip())
        scm = re.match(r"^scene\s+([^:]+?)(?:\s+(?:with|at)\s+.*)?$", l)
        if scm:
            all_scenes.add(scm.group(1).strip())
        pm = re.match(r"^play\s+\w+\s+([^\s]+)", l)
        if pm:
            all_plays.add(pm.group(1).strip())

visited = set()
queue = ["start"]
while queue:
    node = queue.pop(0)
    if node in visited:
        continue
    visited.add(node)
    if node in labels:
        for nxt in labels[node]["edges"]:
            if nxt not in visited:
                queue.append(nxt)

expected_endings = [f"e{b}{t}" for b in (1, 2, 3) for t in ("a", "b", "c")]
expected_cgs = ["cg_01_first_snow", "cg_02_apple_toast", "cg_03_candlelight_nave", "cg_04_star_and_hearth"]

gallery_endings = re.findall(r'"id":\s*"(e\d[a-c])"', GALLERIES_RPY)
gallery_replays = re.findall(r'"replay":\s*"([^"]+)"', GALLERIES_RPY)
gallery_cgs = re.findall(r'"id":\s*"(cg_0\d_[^"]+)"', GALLERIES_RPY)

errors = []
for eid in expected_endings:
    lbl = f"ending_{eid}"
    if lbl not in visited:
        errors.append(f"Ending label {lbl} NOT reachable from start!")
    if eid not in ending_unlocks or not (ending_unlocks[eid] & visited):
        errors.append(f"unlock_ending('{eid}') NOT called on any reachable path!")
    if eid not in gallery_endings:
        errors.append(f"Ending {eid} missing from galleries.rpy!")

for rep in gallery_replays:
    if rep not in labels:
        errors.append(f"Gallery replay label '{rep}' does not exist!")

for cid in expected_cgs:
    if cid not in all_scenes:
        errors.append(f"CG '{cid}' never shown via scene!")
    if cid not in cg_unlocks or not (cg_unlocks[cid] & visited):
        errors.append(f"unlock_cg('{cid}') NOT called on any reachable path!")
    if cid not in gallery_cgs:
        errors.append(f"CG {cid} missing from galleries.rpy!")

defined_images = {}
for m in re.finditer(r'^image\s+(.+?)\s*=\s*(.+)$', IMAGES_RPY, re.M):
    defined_images[m.group(1).strip()] = m.group(2).strip()

if any("placeholders" in l for l in IMAGES_RPY.splitlines() if not l.strip().startswith("#")):
    errors.append("images.rpy still references placeholders!")

for tag in sorted(all_shows | all_scenes):
    if tag not in defined_images:
        errors.append(f"Image tag '{tag}' referenced in script but not defined in images.rpy!")
        continue
    expr = defined_images[tag]
    fm = re.search(r'"(images/[^"]+|gui/[^"]+)"', expr)
    hm = re.search(r'_holo_sprite\("([^"]+)"\)', expr)
    if fm:
        rel = fm.group(1)
        if not os.path.isfile(os.path.join(ROOT, rel)):
            errors.append(f"Missing image file on disk for '{tag}': {rel}")
    elif hm:
        rel = f"images/sprites/{hm.group(1)}.webp"
        if not os.path.isfile(os.path.join(ROOT, rel)):
            errors.append(f"Missing sprite file on disk for '{tag}': {rel}")

for pf in ("patch_blink.webp", "patch_talk_half.webp", "patch_talk_open.webp"):
    if not os.path.isfile(os.path.join(ROOT, "images/sprites", pf)):
        errors.append(f"Missing sprite patch on disk: {pf}")

defined_audio = {}
for m in re.finditer(r'^define\s+(audio\.[a-zA-Z0-9_]+)\s*=\s*"([^"]+)"', AUDIO_RPY, re.M):
    defined_audio[m.group(1)] = m.group(2)

for ref in sorted(all_plays):
    if ref.startswith("audio."):
        if ref not in defined_audio:
            errors.append(f"Audio ref '{ref}' not defined in audio.rpy!")
        else:
            rel = defined_audio[ref]
            if not os.path.isfile(os.path.join(ROOT, rel)):
                errors.append(f"Missing audio file on disk for '{ref}': {rel}")
    else:
        rel = ref.strip("\"'")
        if not os.path.isfile(os.path.join(ROOT, rel)):
            errors.append(f"Missing literal audio file on disk: {rel}")

print(f"Reachable labels from start ({len(visited)}): {sorted(visited)}")
print(f"Endings reachable & unlocked: {sum(1 for e in expected_endings if f'ending_{e}' in visited and e in ending_unlocks)}/9")
print(f"CGs shown & unlocked: {sum(1 for c in expected_cgs if c in all_scenes and c in cg_unlocks)}/4")
print(f"Gallery replay labels valid: {sum(1 for r in gallery_replays if r in labels)}/{len(gallery_replays)}")
print(f"Unique sprites verified: {len(all_shows)} | BGs+CGs verified: {len(all_scenes)} | Audio refs verified: {len(all_plays)}")
if errors:
    print("ERRORS:")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print("QA VERIFICATION: ALL CHECKS PASSED (0 broken refs, 0 placeholder leaks).")
