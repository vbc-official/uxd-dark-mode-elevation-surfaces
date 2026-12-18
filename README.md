# Crafting Balanced Dark Mode Surfaces, Borders, and Elevation (Thiết kế giao diện Dark Mode cân bằng bề mặt, đường viền và độ nổi)

> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-dark-mode-elevation-surfaces` | **License:** MIT

- **EN:** Designs eye-friendly, legible dark mode themes using calibrated off-black surfaces, tonal elevation steps, desaturated accents, and crisp hairline borders.
- **VI:** **Thiết kế giao diện Dark Mode cân bằng bề mặt, đường viền và độ nổi** - Thiết kế giao diện tối (Dark Mode) dịu mắt và dễ đọc bằng bảng màu nền đen xám hiệu chỉnh, các bậc nâng tông bề mặt, màu nhấn giảm bão hòa và đường viền mảnh sắc nét.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Crafting Balanced Dark Mode Surfaces, Borders, and Elevation** (**Thiết kế giao diện Dark Mode cân bằng bề mặt, đường viền và độ nổi**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Adding dark mode to an existing light-mode application or design system.
- Fixing harsh pure-black (#000000) themes, muddy gray cards, or glowing neon brand colors in dark UI.
- Establishing elevation hierarchy when traditional dark drop shadows become invisible.

**Sample Prompts (EN / VI):**
- *"Use `uxd-dark-mode-elevation-surfaces` to execute Crafting Balanced Dark Mode Surfaces, Borders, and Elevation for my current project."*
- *"Áp dụng skill `uxd-dark-mode-elevation-surfaces` (Thiết kế giao diện Dark Mode cân bằng bề mặt, đường viền và độ nổi) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Crafting Balanced Dark Mode Surfaces, Borders, and Elevation."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Use deep neutral grays or subtle cool/warm slates (e.g., #0B0F17 to #12151C) instead of pure #000000 to reduce halation and eye strain.
- Communicate elevation in dark mode through progressive surface lightness (higher = slightly lighter) and subtle 1px top/all-around borders rather than heavy shadows.
- Desaturate and slightly lighten primary/status hues in dark mode so colored text and icons remain legible without vibrating.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Light-Mode Semantic Tokens** | Existing background, surface, text, border, and accent semantic tokens. |
| **Brand Hue & Mood** | Whether dark surfaces should be pure neutral, cool-tinted, or warm-tinted. |
| **Elevation Tiers** | Number of stacked layers (Canvas, Card, Popover/Dropdown, Modal, Tooltip). |
| **Contrast Requirements** | WCAG 2.2 AA / APCA targets for text, muted captions, and borders. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Light-Mode Semantic Tokens": "<Existing background, surface, text, border, and >",
  "Brand Hue & Mood": "<Whether dark surfaces should be pure neutral, co>",
  "Elevation Tiers": "<Number of stacked layers (Canvas, Card, Popover/>",
  "Contrast Requirements": "<WCAG 2.2 AA / APCA targets for text, muted capti>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Define the Tonal Surface Ladder
  - Set base canvas (Level 0) around 5-8% lightness (e.g., #0D1117 or #111318), avoiding #000000 except for optional OLED mode.
  - Step each higher surface (Card Level 1, Elevated/Dropdown Level 2, Modal Level 3) up by +3% to +5% lightness.

### Step 2: Calibrate Text & Muted Foreground Hierarchy
  - Use soft off-white (#F3F4F6 or ~90-95% lightness) for primary text instead of stark #FFFFFF to prevent halation.
  - Verify secondary and muted text still pass >= 4.5:1 (or APCA Lc >= 60) on the highest elevated surface, not just the base canvas.

### Step 3: Adapt Borders, Dividers, and Shadows
  - Use low-opacity white borders (e.g., rgba(255,255,255,0.08-0.14)) or calibrated solid gray borders to separate adjacent dark surfaces.
  - Pair subtle dark drop shadows with a 1px crisp border on floating popovers and modals so edges remain distinct.

### Step 4: Tune Brand Accents & Semantic Status Colors
  - Shift primary and status text/icon tokens toward lighter, slightly desaturated steps (e.g., 300-400 ramp steps instead of 600-700).
  - Use low-opacity tinted backgrounds (e.g., 12-18% alpha) with bright semantic text for alert banners and status badges.

### Step 5: Audit Images, Charts, and Theme Switching
  - Inspect transparent-background logos, illustrations, and user avatars so dark marks do not disappear into dark cards.
  - Support 'System', 'Light', and 'Dark' preferences without flash-of-wrong-theme on initial page load.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Surface Step Rule: Each elevation tier increases surface lightness by ~3-5% (Level 0 < Level 1 < Level 2 < Level 3).
- Halation Guard: Keep primary text between #E5E7EB and #F4F5F7 on ~#0E1117 canvas (~14:1-16:1 contrast, comfortable yet crisp).
- Border Contrast Floor: Interactive input borders in dark mode must still achieve >= 3:1 against the surrounding card surface.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Simply inverting light-mode hex values, producing blinding neon accents and unreadable dark-on-darker states.
- [!] Relying solely on box-shadow for cards and dropdowns on #121212 backgrounds where shadows are practically invisible.
- [!] Forgetting dark-mode contrast checks on disabled states, chart gridlines, and syntax-highlighted code.

### Verification Checklist
- [ ] Dark-mode surface elevation ladder (Level 0-4) with hex/OKLCH values.
- [ ] Complete semantic token mapping mirroring all light-mode keys.
- [ ] Contrast audit confirming >= 4.5:1 text and >= 3:1 input/focus boundaries on elevated surfaces.
- [ ] Media/SVG adaptation checklist preventing invisible dark logos or harsh white image boxes.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/uxd-dark-mode-elevation-surfaces.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\uxd-dark-mode-elevation-surfaces` (Windows) or `~/.gemini/config/plugins/uxd-dark-mode-elevation-surfaces` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/uxd-dark-mode-elevation-surfaces/` into `.agents/skills/uxd-dark-mode-elevation-surfaces` or `.claude/skills/uxd-dark-mode-elevation-surfaces`.

### Repository Layout / Cấu trúc tệp
```text
uxd-dark-mode-elevation-surfaces/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/uxd-dark-mode-elevation-surfaces/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
