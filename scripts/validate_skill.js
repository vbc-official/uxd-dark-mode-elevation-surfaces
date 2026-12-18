#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
