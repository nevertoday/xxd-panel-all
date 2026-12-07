#!/usr/bin/env python3
"""Block publication when a sample image shows an identity document.

Reads the text in every assets/examples image with macOS Vision OCR and fails
on identity-card, passport or bank-card wording, or on a 15-18 digit number.
Exit 1 blocks publication: look at each flagged image; remove a real document,
and rerun. A false alarm (a barcode, a blank form) needs the owner's say-so.
  python3 scripts/sample_privacy.py --root .. --panel 060
  python3 scripts/sample_privacy.py --root .. --panel 060 --history   # also every image in git history
Also check sample *inputs* before generating: --files <image>...
macOS only (swiftc + Vision). No network, no model calls, never writes the repos.
"""
from pathlib import Path
import argparse
import hashlib
import os
import subprocess
import sys
import tempfile

SWIFT = r'''
import Foundation
import Vision
import AppKit
let strong = ["公民身份","身份号码","居民身份证","身份证","签发机关","护照","PASSPORT","Passport","银联","UnionPay"]
let weak = ["有效期限","住址","出生","民族","姓名","性别"]
for line in FileHandle.standardInput.readDataToEndOfFile().split(separator: 10) {
  let path = String(decoding: line, as: UTF8.self)
  guard let img = NSImage(contentsOfFile: path),
        let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { print("\(path)\tunreadable"); continue }
  let req = VNRecognizeTextRequest()
  req.recognitionLanguages = ["zh-Hans", "en-US"]
  req.recognitionLevel = .accurate
  try? VNImageRequestHandler(cgImage: cg).perform([req])
  let text = (req.results ?? []).compactMap { $0.topCandidates(1).first?.string }.joined(separator: " ")
  let s = strong.filter { text.contains($0) }, w = weak.filter { text.contains($0) }
  let num = text.range(of: "[0-9]{15,18}[0-9Xx]?", options: .regularExpression) != nil
  if !s.isEmpty || w.count >= 2 || num { print("\(path)\t\((s + w).joined(separator: ","))\(num ? " long-number" : "")") }
}
'''
IMAGE = ('.png', '.jpg', '.jpeg', '.webp')


def helper() -> Path:
    cache = Path(os.environ.get('TMPDIR', tempfile.gettempdir())) / 'xxd-sample-privacy'
    exe = cache / hashlib.sha256(SWIFT.encode()).hexdigest()[:12]
    if not exe.exists():
        cache.mkdir(parents=True, exist_ok=True)
        src = cache / 'ocr.swift'
        src.write_text(SWIFT)
        subprocess.run(['swiftc', '-O', str(src), '-o', str(exe)], check=True, capture_output=True)
    return exe


def history_images(repo: Path, out: Path) -> list[Path]:
    """Every image blob ever committed, written to out/ so OCR can read it."""
    objs = subprocess.run(['git', '-C', repo, 'rev-list', '--all', '--objects'],
                          capture_output=True, text=True, check=True).stdout
    seen, files = set(), []
    for line in objs.splitlines():
        sha, _, name = line.partition(' ')
        if not name.lower().endswith(IMAGE) or sha in seen:
            continue
        seen.add(sha)
        f = out / f'{repo.name}--{sha}{Path(name).suffix}'
        f.write_bytes(subprocess.run(['git', '-C', repo, 'cat-file', '-p', sha], capture_output=True, check=True).stdout)
        files.append(f)
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path)
    parser.add_argument('--panel', type=int, action='append')
    parser.add_argument('--history', action='store_true', help='also scan every image in git history')
    parser.add_argument('--files', type=Path, nargs='+', help='scan these images (e.g. sample inputs)')
    args = parser.parse_args()
    files: list[Path] = list(args.files or [])
    with tempfile.TemporaryDirectory() as tmp:
        if args.root:
            root = args.root.resolve()
            dirs = ([root / f'xxd-panel-{n:03}' for n in args.panel] if args.panel else
                    sorted(root.glob('xxd-panel-[0-9][0-9][0-9]')))
            for d in dirs:
                files += sorted(p for p in (d / 'assets/examples').glob('*') if p.suffix.lower() in IMAGE)
                if args.history and (d / '.git').exists():
                    files += history_images(d, Path(tmp))
        if not files:
            parser.error('nothing to scan: give --root (with --panel) or --files')
        out = subprocess.run([helper()], input='\n'.join(map(str, files)), capture_output=True, text=True, check=True).stdout
    hits = [line for line in out.splitlines() if line.strip()]
    for line in hits:
        print(line)
    print(f'{len(files)} image(s) checked; {len(hits)} flagged', file=sys.stderr)
    sys.exit(1 if hits else 0)


if __name__ == '__main__':
    main()
