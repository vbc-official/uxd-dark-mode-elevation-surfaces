#!/usr/bin/env python3
"""Python runner and input validator for uxd-dark-mode-elevation-surfaces."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "297",
  "slug": "uxd-dark-mode-elevation-surfaces",
  "title": "Crafting Balanced Dark Mode Surfaces, Borders, and Elevation",
  "description": "Designs eye-friendly, legible dark mode themes using calibrated off-black surfaces, tonal elevation steps, desaturated accents, and crisp hairline borders.",
  "category": "UI/UX & Design Systems",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Light-Mode Semantic Tokens",
      "detail": "Existing background, surface, text, border, and accent semantic tokens."
    },
    {
      "field": "Brand Hue & Mood",
      "detail": "Whether dark surfaces should be pure neutral, cool-tinted, or warm-tinted."
    },
    {
      "field": "Elevation Tiers",
      "detail": "Number of stacked layers (Canvas, Card, Popover/Dropdown, Modal, Tooltip)."
    },
    {
      "field": "Contrast Requirements",
      "detail": "WCAG 2.2 AA / APCA targets for text, muted captions, and borders."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Define the Tonal Surface Ladder",
      "actions": [
        "Set base canvas (Level 0) around 5-8% lightness (e.g., #0D1117 or #111318), avoiding #000000 except for optional OLED mode.",
        "Step each higher surface (Card Level 1, Elevated/Dropdown Level 2, Modal Level 3) up by +3% to +5% lightness."
      ]
    },
    {
      "stepTitle": "Calibrate Text & Muted Foreground Hierarchy",
      "actions": [
        "Use soft off-white (#F3F4F6 or ~90-95% lightness) for primary text instead of stark #FFFFFF to prevent halation.",
        "Verify secondary and muted text still pass >= 4.5:1 (or APCA Lc >= 60) on the highest elevated surface, not just the base canvas."
      ]
    },
    {
      "stepTitle": "Adapt Borders, Dividers, and Shadows",
      "actions": [
        "Use low-opacity white borders (e.g., rgba(255,255,255,0.08-0.14)) or calibrated solid gray borders to separate adjacent dark surfaces.",
        "Pair subtle dark drop shadows with a 1px crisp border on floating popovers and modals so edges remain distinct."
      ]
    },
    {
      "stepTitle": "Tune Brand Accents & Semantic Status Colors",
      "actions": [
        "Shift primary and status text/icon tokens toward lighter, slightly desaturated steps (e.g., 300-400 ramp steps instead of 600-700).",
        "Use low-opacity tinted backgrounds (e.g., 12-18% alpha) with bright semantic text for alert banners and status badges."
      ]
    },
    {
      "stepTitle": "Audit Images, Charts, and Theme Switching",
      "actions": [
        "Inspect transparent-background logos, illustrations, and user avatars so dark marks do not disappear into dark cards.",
        "Support 'System', 'Light', and 'Dark' preferences without flash-of-wrong-theme on initial page load."
      ]
    }
  ],
  "rules": [
    "Surface Step Rule: Each elevation tier increases surface lightness by ~3-5% (Level 0 < Level 1 < Level 2 < Level 3).",
    "Halation Guard: Keep primary text between #E5E7EB and #F4F5F7 on ~#0E1117 canvas (~14:1-16:1 contrast, comfortable yet crisp).",
    "Border Contrast Floor: Interactive input borders in dark mode must still achieve >= 3:1 against the surrounding card surface."
  ],
  "pitfalls": [
    "Simply inverting light-mode hex values, producing blinding neon accents and unreadable dark-on-darker states.",
    "Relying solely on box-shadow for cards and dropdowns on #121212 backgrounds where shadows are practically invisible.",
    "Forgetting dark-mode contrast checks on disabled states, chart gridlines, and syntax-highlighted code."
  ],
  "checklist": [
    "Dark-mode surface elevation ladder (Level 0-4) with hex/OKLCH values.",
    "Complete semantic token mapping mirroring all light-mode keys.",
    "Contrast audit confirming >= 4.5:1 text and >= 3:1 input/focus boundaries on elevated surfaces.",
    "Media/SVG adaptation checklist preventing invisible dark logos or harsh white image boxes."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
