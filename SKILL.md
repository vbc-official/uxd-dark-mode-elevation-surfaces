---
name: uxd-dark-mode-elevation-surfaces
description: >-
  Use when: Adding dark mode to an existing light-mode application or design system. Designs eye-friendly, legible dark mode themes using calibrated off-black surfaces, tonal elevation steps, desaturated accents, and crisp hairline borders. Produces: Dark-mode surface elevation ladder (Level 0-4) with hex/OKLCH values. | Kích hoạt khi cần: Thiết kế giao diện Dark Mode cân bằng bề mặt, đường viền và độ nổi - Thiết kế giao diện tối (Dark Mode) dịu mắt và dễ đọc bằng bảng màu nền đen xám hiệu chỉnh, các bậc nâng tông bề mặt, màu nhấn giảm bão hòa và đường viền mảnh sắc nét..
---

# Crafting Balanced Dark Mode Surfaces, Borders, and Elevation (Thiết kế giao diện Dark Mode cân bằng bề mặt, đường viền và độ nổi)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-dark-mode-elevation-surfaces`
> **VI Summary:** Thiết kế giao diện tối (Dark Mode) dịu mắt và dễ đọc bằng bảng màu nền đen xám hiệu chỉnh, các bậc nâng tông bề mặt, màu nhấn giảm bão hòa và đường viền mảnh sắc nét.

## 1. When to Use / Khi nào kích hoạt
- Adding dark mode to an existing light-mode application or design system.
- Fixing harsh pure-black (#000000) themes, muddy gray cards, or glowing neon brand colors in dark UI.
- Establishing elevation hierarchy when traditional dark drop shadows become invisible.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Use deep neutral grays or subtle cool/warm slates (e.g., #0B0F17 to #12151C) instead of pure #000000 to reduce halation and eye strain.
- Communicate elevation in dark mode through progressive surface lightness (higher = slightly lighter) and subtle 1px top/all-around borders rather than heavy shadows.
- Desaturate and slightly lighten primary/status hues in dark mode so colored text and icons remain legible without vibrating.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Light-Mode Semantic Tokens** | Existing background, surface, text, border, and accent semantic tokens. |
| **Brand Hue & Mood** | Whether dark surfaces should be pure neutral, cool-tinted, or warm-tinted. |
| **Elevation Tiers** | Number of stacked layers (Canvas, Card, Popover/Dropdown, Modal, Tooltip). |
| **Contrast Requirements** | WCAG 2.2 AA / APCA targets for text, muted captions, and borders. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Surface Step Rule: Each elevation tier increases surface lightness by ~3-5% (Level 0 < Level 1 < Level 2 < Level 3).
- Halation Guard: Keep primary text between #E5E7EB and #F4F5F7 on ~#0E1117 canvas (~14:1-16:1 contrast, comfortable yet crisp).
- Border Contrast Floor: Interactive input borders in dark mode must still achieve >= 3:1 against the surrounding card surface.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Simply inverting light-mode hex values, producing blinding neon accents and unreadable dark-on-darker states.
- [!] Relying solely on box-shadow for cards and dropdowns on #121212 backgrounds where shadows are practically invisible.
- [!] Forgetting dark-mode contrast checks on disabled states, chart gridlines, and syntax-highlighted code.

### Verification Checklist
- [ ] Dark-mode surface elevation ladder (Level 0-4) with hex/OKLCH values.
- [ ] Complete semantic token mapping mirroring all light-mode keys.
- [ ] Contrast audit confirming >= 4.5:1 text and >= 3:1 input/focus boundaries on elevated surfaces.
- [ ] Media/SVG adaptation checklist preventing invisible dark logos or harsh white image boxes.
