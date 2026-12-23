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
"""Merges same-format Cobertura or JaCoCo XML reports into a single file.

Usage: merge_coverage.py <output.xml> <report>[:<prefix>] [...]

Exits 1 if inputs are mixed, unsupported, unreadable, malformed, or contain a
duplicate JaCoCo (package, sourcefile) after prefixing.
"""

import sys
import xml.etree.ElementTree as ET


def _int_attr(elem, name):
  return int(elem.get(name) or 0)


def _rate(covered, valid):
  return f"{covered / valid:.6f}" if valid else "0"


def _detect_format(root):
  if root.tag == "coverage" and root.get("line-rate") is not None:
    return "cobertura"
  if root.tag == "report":
    return "jacoco"
  return None


def _merge_cobertura(entries):
  out = ET.Element("coverage")
  packages = ET.SubElement(out, "packages")
  totals = {
      "lines-covered": 0,
      "lines-valid": 0,
      "branches-covered": 0,
      "branches-valid": 0,
  }
  for root, prefix in entries:
    for attr in totals:
      totals[attr] += _int_attr(root, attr)
    if prefix:
      for cls in root.findall(".//class"):
        cls.set("filename", prefix + cls.get("filename", ""))
    packages.extend(root.findall(".//package"))

  for attr, value in totals.items():
    out.set(attr, str(value))
  out.set("line-rate", _rate(totals["lines-covered"], totals["lines-valid"]))
  out.set(
      "branch-rate", _rate(totals["branches-covered"], totals["branches-valid"])
  )
  return out


def _add_jacoco_packages(out, root, base, seen):
  for pkg in root.findall("package"):
    name = pkg.get("name", "")
    if base:
      name = f"{base}/{name}" if name else base
      pkg.set("name", name)
    for sf in pkg.findall("sourcefile"):
      key = (name, sf.get("name", ""))
      if key in seen:
        return False
      seen.add(key)
    out.append(pkg)
  return True


def _merge_jacoco(entries):
  out = ET.Element("report", {"name": "merged"})
  seen = set()
  counters = {}
  for root, prefix in entries:
    if not _add_jacoco_packages(out, root, prefix.rstrip("/"), seen):
      return None
    for counter in root.findall("counter"):
      ctype = counter.get("type")
      if not ctype:
        continue
      missed, covered = counters.get(ctype, (0, 0))
      counters[ctype] = (
          missed + _int_attr(counter, "missed"),
          covered + _int_attr(counter, "covered"),
      )

  for ctype, (missed, covered) in counters.items():
    ET.SubElement(out, "counter", {
        "type": ctype,
        "missed": str(missed),
        "covered": str(covered),
    })
  return out


_MERGERS = {"cobertura": _merge_cobertura, "jacoco": _merge_jacoco}


def _load_entries(specs):
  entries = []
  fmt = None
  for spec in specs:
    path, _, prefix = spec.partition(":")
    root = ET.parse(path).getroot()
    report_fmt = _detect_format(root)
    if report_fmt is None or (fmt is not None and report_fmt != fmt):
      return None, None
    fmt = report_fmt
    entries.append((root, prefix))
  return fmt, entries


def main():
  if len(sys.argv) < 3:
    return 1
  try:
    fmt, entries = _load_entries(sys.argv[2:])
    if not fmt:
      return 1
    merged = _MERGERS[fmt](entries)
  except (ET.ParseError, OSError, ValueError):
    return 1
  if merged is None:
    return 1
  ET.ElementTree(merged).write(
      sys.argv[1], encoding="utf-8", xml_declaration=True
  )
  return 0


if __name__ == "__main__":
  sys.exit(main())
