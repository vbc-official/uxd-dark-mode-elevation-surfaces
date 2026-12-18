#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="297"
SKILL_SLUG="uxd-dark-mode-elevation-surfaces"
REPO_URL="https://github.com/vbc-official/uxd-dark-mode-elevation-surfaces.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Light-Mode Semantic Tokens" "Existing background, surface, text, border, and accent semantic tokens."
  printf '  - %s: %s\n' "Brand Hue & Mood" "Whether dark surfaces should be pure neutral, cool-tinted, or warm-tinted."
  printf '  - %s: %s\n' "Elevation Tiers" "Number of stacked layers (Canvas, Card, Popover/Dropdown, Modal, Tooltip)."
  printf '  - %s: %s\n' "Contrast Requirements" "WCAG 2.2 AA / APCA targets for text, muted captions, and borders."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Dark-mode surface elevation ladder (Level 0-4) with hex/OKLCH values."
  printf '%s\n' "2. [ ] Complete semantic token mapping mirroring all light-mode keys."
  printf '%s\n' "3. [ ] Contrast audit confirming >= 4.5:1 text and >= 3:1 input/focus boundaries on elevated surfaces."
  printf '%s\n' "4. [ ] Media/SVG adaptation checklist preventing invisible dark logos or harsh white image boxes."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
