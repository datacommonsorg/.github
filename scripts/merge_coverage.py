# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Merges same-format Cobertura or JaCoCo XML coverage reports into one file.

Usage: merge_coverage.py <output.xml> <report>[:<prefix>] [...]

Applying any :<prefix> directly lets upload_coverage.sh send a single
partial=false report per CI job instead of --partial + a commit-wide `final`
call (which races when concurrent jobs upload different languages for the same
commit). Exits 1 if formats are mixed/unsupported, XML is unreadable/malformed,
or a JaCoCo (package, sourcefile) appears twice after prefixing.
"""

import sys
import xml.etree.ElementTree as ET


def detect_format(root):
  if root.tag == "coverage" and root.get("line-rate") is not None:
    return "cobertura"
  if root.tag == "report":
    return "jacoco"
  return None


def merge_cobertura(entries):
  out = ET.Element("coverage")
  packages = ET.SubElement(out, "packages")
  covered = valid = 0
  branches_covered = branches_valid = 0
  for root, prefix in entries:
    covered += int(root.get("lines-covered") or 0)
    valid += int(root.get("lines-valid") or 0)
    branches_covered += int(root.get("branches-covered") or 0)
    branches_valid += int(root.get("branches-valid") or 0)
    for pkg in root.findall(".//package"):
      if prefix:
        for cls in pkg.findall(".//class"):
          cls.set("filename", prefix + cls.get("filename", ""))
      packages.append(pkg)
  out.set("line-rate", f"{covered / valid:.6f}" if valid else "0")
  out.set(
      "branch-rate",
      f"{branches_covered / branches_valid:.6f}" if branches_valid else "0",
  )
  out.set("lines-covered", str(covered))
  out.set("lines-valid", str(valid))
  out.set("branches-covered", str(branches_covered))
  out.set("branches-valid", str(branches_valid))
  return out


def merge_jacoco(entries):
  out = ET.Element("report", {"name": "merged"})
  seen = set()
  counters = {}
  for root, prefix in entries:
    base = prefix.rstrip("/")
    for pkg in root.findall("package"):
      name = pkg.get("name", "")
      if base:
        name = f"{base}/{name}" if name else base
        pkg.set("name", name)
      for sf in pkg.findall("sourcefile"):
        key = (name, sf.get("name", ""))
        if key in seen:
          return None
        seen.add(key)
      out.append(pkg)
    for counter in root.findall("counter"):
      ctype = counter.get("type")
      if not ctype:
        continue
      missed, covered = counters.get(ctype, (0, 0))
      counters[ctype] = (
          missed + int(counter.get("missed") or 0),
          covered + int(counter.get("covered") or 0),
      )
  for ctype, (missed, covered) in counters.items():
    ET.SubElement(
        out,
        "counter",
        {"type": ctype, "missed": str(missed), "covered": str(covered)},
    )
  return out


def main():
  if len(sys.argv) < 3:
    return 1
  out_path = sys.argv[1]
  entries = []
  fmt = None
  for spec in sys.argv[2:]:
    path, _, prefix = spec.partition(":")
    try:
      root = ET.parse(path).getroot()
    except (ET.ParseError, OSError):
      return 1
    report_fmt = detect_format(root)
    if report_fmt is None or (fmt is not None and report_fmt != fmt):
      return 1
    fmt = report_fmt
    entries.append((root, prefix))

  merged = (
      merge_cobertura(entries) if fmt == "cobertura" else merge_jacoco(entries)
  )
  if merged is None:
    return 1
  ET.ElementTree(merged).write(
      out_path, encoding="utf-8", xml_declaration=True
  )
  return 0


if __name__ == "__main__":
  sys.exit(main())
