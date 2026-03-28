---
name: company_feature_concept
description: "James Simonelli's feature concept slide generator. Always use this skill IN ADDITION to the base pptx skill whenever creating feature concept presentations for job applications. Covers color palette, typography, exact slide template coordinates, company branding, generation workflow, citations, and verification. Trigger whenever James asks to build a feature concept slide, pitch slide, or product concept for a company. Read this BEFORE generating any slide code."
---

# James Simonelli — PPTX Style Guide

**This skill supplements the base `pptx` skill. Always read and follow the base skill's creation/editing/QA workflow. This file only overrides design decisions.**

---

## Color Palette

| Role | Color | Hex | Usage |
|------|-------|-----|-------|
| **Primary** | Deep Teal | `007090` | Dark slide backgrounds, header bars, section dividers |
| **Accent** | Bright Cyan | `01A7C2` | Stat callouts, highlights, key metrics, icons, underlines |
| **Secondary** | Steel Blue-Gray | `A3BAC3` | Subtle backgrounds, borders, card fills, supporting shapes |
| **Text (light bg)** | Dark Charcoal | `2D3436` | Body text and headers on light/white slides |
| **Text (dark bg)** | White | `FFFFFF` | Body text and headers on primary-colored slides |
| **Light background** | Off-White | `F4F7F9` | Default light slide background (never pure white) |

### Color Rules
- **Never use pure white (`FFFFFF`) as a slide background.** Use `F4F7F9` (off-white with a cool tint) instead.
- **Never use pure black for text.** Use `2D3436` (dark charcoal).
- **Accent (`01A7C2`) is for emphasis only** — stat numbers, KPI values, icon fills, key phrases. Never use it for large background areas.
- **Dark/light structure:** The header area uses the light slide background (`F4F7F9`) with dark blue text. The footer bar uses primary (`007090`) as the only dark element. This creates a clean, open feel with a grounded footer.
- **Secondary (`A3BAC3`) at reduced opacity (15-25%)** works well for card backgrounds and content containers on light slides.

---

## Typography

| Element | Font | Weight | Size | Color |
|---------|------|--------|------|-------|
| Slide title | Calibri | Bold | 32pt | Primary `007090` |
| Subtitle | Calibri Light | Italic | 12pt | Accent `01A7C2` |
| Section header | Calibri | Bold | 10pt (letter-spaced) | Primary `007090` |
| Body text | Calibri Light | Regular | 10pt | Charcoal `2D3436` |
| Right-col heading | Calibri | Bold | 28pt | Primary `007090` |
| Stat number | Calibri | Bold | 22pt | Accent `01A7C2` |
| Stat label | Calibri Light | Regular | 8pt | Charcoal `2D3436` |
| Stat section title | Calibri | Bold | 12pt | Primary `007090` |
| Diagram label | Calibri | Regular | 7.5pt | `2D3436` or `01A7C2` |
| Card label | Calibri Light | Regular | 7pt | Charcoal `2D3436` |
| Caption / source | Calibri Light | Regular | 9-10pt | `A3BAC3` |
| Footer "WHY NOW" | Calibri | Bold | 9.5pt | Accent `01A7C2` |
| Footer body | Calibri Light | Regular | 9.5pt | White `FFFFFF` |
| Contact name | Calibri | Bold | 9pt | White `FFFFFF` |
| Contact email | Calibri Light | Regular | 8pt | Secondary `A3BAC3` |

### Typography Rules
- **Left-align all body text and section headers.** Center-align the "Feature Concept" heading and diagram labels. Right-align the stat section title ("Success Measures").
- **One idea per slide.** If you need more than 3-4 lines of body text, split the slide.
- **Bullets use filled dot (●)** in accent color at 6pt with 0.2" hanging indent. No em-dashes, no standard bullet characters.
- **Stat callouts always use the accent color** (`01A7C2`) for the number at 22pt bold, with the label in charcoal `2D3436` at 8pt beneath.

---

## Layout — Two-Column Default

James's preferred layout is **two-column: visual left, text right** (or reversed for variety). Apply this as the default unless the content clearly calls for something else.

### Two-Column Structure
```
|  0.5" margin  |
|               |
|  [LEFT COL]   |   [RIGHT COL]    |
|  45-50% width |   45-50% width   |
|               |                   |
|  Visual:      |   Text:           |
|  - Image      |   - Header        |
|  - Icon grid  |   - 2-3 lines     |
|  - Chart      |   - Stat callout  |
|  - Shape art  |                   |
|               |
|  0.5" margin  |
```

### Layout Rules
- **Column gap:** 0.4-0.5" between columns
- **Margins:** 0.5" on all sides, minimum
- **Alternate visual side:** If slide 2 has visual-left, slide 3 should have visual-right
- **Visual column fill:** Use a shape with secondary color (`A3BAC3` at 15-20% opacity) as a container, or a full-bleed color block with primary (`007090`)
- **Never leave the visual column empty.** If no image is available, use an icon, a shape composition, or a large stat number as the visual anchor

### Acceptable Alternate Layouts
When two-column doesn't fit the content, use one of these:
1. **Full-width stat banner** — 2-3 large stat callouts in a horizontal row (for KPI slides)
2. **Icon row** — 3 icons in colored circles with header + one-line description beneath each
3. **Single focus** — One centered statement or question in large type on a dark background (for transition or impact slides)

---

## Slide Structure — Feature Concept Template

When building feature concept slides (job application deliverables), follow this specific structure with the exact measurements below.

### Single Slide: Feature Concept
```
┌──────────────────────────────────────────────────┐
│  [NO BG — uses slide bg F4F7F9]                  │
│                                                  │
│  FEATURE NAME              Company logo PNG      │
│  Subtitle (accent italic)   (x=8.05", y=0.32")  │
│  ─────────────── thin grey divider (y=1.04") ────│
├──────────────────────┬───────────────────────────┤
│                      │                           │
│  THE PROBLEM         │   "Feature Concept"       │
│    ● Bullet 1 (≤25w)│   (right-aligned, 28pt)   │
│    ● Bullet 2 (≤25w)│   ── accent line ──       │
│                      │   [flow diagram, 0.65"    │
│  THE SOLUTION        │    circles + arrows]      │
│    ● Bullet 1 (≤25w)│   [3 output mini cards]   │
│    ● Bullet 2 (≤25w)│                           │
│    [2mm grey pad]    │                           │
├──────────────────────┴───────────────────────────┤
│  Success Measures │ KPI 1  │  KPI 2  │  KPI 3   │
│  (right-aligned)  │        │         │          │
│                   │        │         │          │
│  ~~~~~~~~~~~~ 2mm gap ~~~~~~~~~~~~               │
├──────────────────────────────────────────────────┤
│  [DARK FOOTER: #007090 at y=5.135"]              │
│  WHY NOW: ...                James Simonelli     │
└──────────────────────────────────────────────────┘
```

### Exact Object Positions (all coordinates in inches)

#### Header Area
| Object | x | y | w | h | Style |
|--------|-----|-----|-----|-----|-------|
| Feature name | 0.500 | 0.181 | 5.500 | 0.490 | Calibri Bold 32pt, `007090`, left-align, margin=0 |
| Subtitle | 0.500 | 0.614 | 6.500 | 0.350 | Calibri Light 12pt, `01A7C2`, italic, margin=0 |
| Company logo (PNG) | 8.050 | 0.321 | 1.600 | 0.256 | Official logo image, transparent PNG |
| Divider line | 0.500 | 1.039 | 9.000 | 0 | `A3BAC3`, 0.75pt width |

#### Left Column — Problem & Solution
| Object | x | y | w | h | Style |
|--------|-----|-----|-----|-----|-------|
| Problem card (bg) | 0.500 | 1.303 | 4.500 | 1.250 | `A3BAC3`, alpha=15000 (15% opacity) |
| "THE PROBLEM" | 0.700 | 1.353 | 4.000 | 0.280 | Calibri Bold 10pt, `007090`, letter-spaced, margin=0 |
| Bullet 1 dot | 0.700 | 1.673 | 0.150 | 0.150 | "●" 6pt, `01A7C2`, margin=0 |
| Bullet 1 text | 0.900 | 1.673 | 3.900 | 0.350 | Calibri Light 10pt, `2D3436`, margin=0 |
| Bullet 2 dot | 0.700 | 2.103 | 0.150 | 0.150 | "●" 6pt, `01A7C2`, margin=0 |
| Bullet 2 text | 0.900 | 2.103 | 3.900 | 0.350 | Calibri Light 10pt, `2D3436`, margin=0 |
| Solution card (bg) | 0.500 | 2.755 | 4.500 | 1.250 | `A3BAC3`, alpha=15000 (15% opacity) |
| "THE SOLUTION" | 0.700 | 2.805 | 4.000 | 0.280 | Calibri Bold 10pt, `007090`, letter-spaced, margin=0 |
| Bullet 3 dot | 0.700 | 3.125 | 0.150 | 0.150 | "●" 6pt, `01A7C2`, margin=0 |
| Bullet 3 text | 0.900 | 3.125 | 3.900 | 0.350 | Calibri Light 10pt, `2D3436`, margin=0 |
| Bullet 4 dot | 0.700 | 3.555 | 0.150 | 0.150 | "●" 6pt, `01A7C2`, margin=0 |
| Bullet 4 text | 0.900 | 3.555 | 3.900 | 0.280 | Calibri Light 10pt, `2D3436`, margin=0 |

#### Right Column — Feature Concept Visual
| Object | x | y | w | h | Style |
|--------|-----|-----|-----|-----|-------|
| "Feature Concept" title | 5.487 | 1.255 | 4.000 | 0.450 | Calibri Bold 28pt, `007090`, **center-aligned**, margin=0 |
| Accent line | 6.887 | 1.784 | 1.200 | 0 | `01A7C2`, 2pt width |
| Diagram circles (3x) | 5.738 / 7.138 / 8.538 | 2.057 | 0.650 | 0.650 | Fill: `007090` (outer) / `01A7C2` (center) |
| Icons inside circles | +0.19" from circle x | +0.166" from circle y | 0.300 | 0.300 | White icon PNGs |
| Diagram labels | -0.20" from circle x | 2.737 | 1.050 | 0.350 | Calibri 7.5pt, **center-aligned**, single-line, margin=0 |
| Connector lines | between circles | 2.372 | 0.700 | ~0 | `01A7C2`, 2pt, with ▶ arrowhead (8pt) |
| Output cards (3x) | 5.563 / 6.987 / 8.363 | 3.328 | 1.000 | 0.600 | White fill, rounded corners |
| Card icon circles | +0.11" from card x | 3.483 | 0.280 | 0.280 | `01A7C2` fill |
| Card icon images | +0.04" from icon circle | +0.04" | 0.200 | 0.200 | White icon PNGs |
| Card labels | +0.46" from card x | 3.370-3.498 | 0.580 | 0.250-0.520 | Calibri Light 7pt, `2D3436`, margin=0 |

#### Stat Banner — "Success Measures"
| Object | x | y | w | h | Style |
|--------|-----|-----|-----|-----|-------|
| White banner bg | 0.500 | 4.204 | 9.000 | 0.720 | White fill |
| "Success Measures" label | 0.697 | 4.372 | 1.385 | 0.360 | Calibri Bold 12pt, `007090`, **right-aligned**, spcBefore=0, spcAfter=0 |
| Vertical divider | 2.360 | 4.285 | 0 | 0.537 | `01A7C2`, 1pt line |
| KPI 1 icon circle | 2.978 | 4.273 | 0.280 | 0.280 | `01A7C2` fill |
| KPI 1 number | 3.328 | 4.223 | 1.500 | 0.350 | Calibri Bold 22pt, `01A7C2`, margin=0 |
| KPI 1 label | 3.328 | 4.553 | 1.800 | 0.360 | Calibri Light 8pt, `2D3436`, margin=0 |
| KPI 2 icon circle | 5.328 | 4.273 | 0.280 | 0.280 | `01A7C2` fill |
| KPI 2 number | 5.678 | 4.223 | 1.500 | 0.350 | Calibri Bold 22pt, `01A7C2`, margin=0 |
| KPI 2 label | 5.678 | 4.553 | 1.800 | 0.360 | Calibri Light 8pt, `2D3436`, margin=0 |
| KPI 3 icon circle | 7.678 | 4.273 | 0.280 | 0.280 | `01A7C2` fill |
| KPI 3 number | 8.028 | 4.223 | 1.500 | 0.350 | Calibri Bold 22pt, `01A7C2`, margin=0 |
| KPI 3 label | 8.028 | 4.553 | 1.800 | 0.360 | Calibri Light 8pt, `2D3436`, margin=0 |

#### Footer
| Object | x | y | w | h | Style |
|--------|-----|-----|-----|-----|-------|
| Footer bar | 0.000 | 5.135 | 10.000 | 0.490 | `007090` fill |
| "WHY NOW:" text | 0.500 | 5.227 | 7.300 | 0.350 | "WHY NOW:" in Calibri Bold 9.5pt `01A7C2`, rest in Calibri Light 9.5pt `FFFFFF`, margin=0 |
| Contact info | 8.000 | 5.210 | 1.800 | 0.350 | Name: Calibri Bold 9pt `FFFFFF`; Email: Calibri Light 8pt `A3BAC3`, **justify-aligned**, margin=0 |

### Content Rules

- **Right-column heading is always "Feature Concept"** in Calibri Bold 28pt, `007090`, **center-aligned**. The actual feature name only appears in the header title (top-left).
- **Problem and Solution** are stacked on the left in grey cards (15% opacity `A3BAC3`), each 4.5" × 1.25".
- **Bullets** use filled dot (●) in accent `01A7C2` at 6pt with 0.2" hanging indent (dot at x=0.7", text at x=0.9").
- **Each bullet** must be 25 words or fewer.
- **Gap between Problem and Solution cards**: ~0.2" (solution card y = problem card y + problem card h + 0.2")
- **Diagram labels** are **center-aligned** and rendered as single-line text.
- **Stat banner** uses "Success Measures" as a right-aligned label (Calibri Bold 12pt, `007090`) on the left side, separated from the 3 KPIs by a vertical accent-colored divider line (1pt, `01A7C2`).
- **No TAM stat** in the banner — only 3 KPIs with icon circles.
- **Company logo** is sourced as a PNG from the web (prefer developer portals or brand asset pages). Position at x=8.05", y=0.321".
- **Subtitle** uses accent color (`01A7C2`), italic, not primary color.

---

## General Rules

1. **No generic clip art or stock imagery.** Use icons, shapes, or data visuals instead.
2. **Every slide must have a visual element.** Text-only slides are not allowed.
3. **No accent lines under titles.** Use whitespace or background color shifts to separate sections.
4. **Round corners on shapes and cards** — use 0.1-0.15" radius for a modern feel.
5. **Consistent spacing** — pick 0.3" gaps between elements and stick with it throughout.
6. **Slide numbers** — bottom-right, Calibri Light 9pt, color `A3BAC3`.
7. **No drop shadows.** Keep it flat and clean.
8. **Icons** — when using icons, place them inside small circles filled with accent (`01A7C2`) and use white icon color for contrast.

---

## Company Branding

When generating a feature concept slide for any company, dynamically adapt the visual identity to match that company's brand. Follow these steps in order:

### 1. Research the Company's Brand
- Search the web for the company's official brand guidelines, press kit, or developer portal (e.g., `[company] brand guidelines`, `[company] press kit`, `[company] developer design guidelines`)
- Identify their **primary color**, **secondary color**, and **accent color** from official sources
- If no official guidelines are found, extract colors from their website or product UI using common sense (e.g., header color = primary, CTA button color = accent)

### 2. Update the Color Palette
Override the default palette for this slide only. Map the company's colors to these roles:

| Role | How to Map |
|------|-----------|
| **Primary** | The company's dominant brand color — used for title text, section headers, "Feature Concept" heading, diagram outer circles, footer bar, "Success Measures" label |
| **Accent** | The company's secondary/CTA color — used for stat numbers, icon circle fills, accent lines, bullet dots, connector lines, "WHY NOW:" label, diagram center circle |
| **Secondary** | A muted/neutral tone from their palette — used for card backgrounds (at 15% opacity), divider lines, subtitle text |
| **Text (light bg)** | Keep `2D3436` (dark charcoal) unless the company uses a specific dark text color |
| **Text (dark bg)** | Keep `FFFFFF` (white) |
| **Light background** | Keep `F4F7F9` unless the company has a branded light background tone |

If the company's primary and accent colors are too similar, choose a contrasting color from their palette for the accent role. If the company only has one brand color, derive the accent by adjusting saturation/brightness and use `A3BAC3` as the secondary.

### 3. Source the Company Logo
- **Always** find and use a PNG or JPEG of the company's official logo
- Prefer: developer portals (`developer.[company].com`), brand asset pages, or official press kits
- Fallback: search for `[company] logo PNG transparent` and download from a reputable source
- If the logo is white-on-transparent, use the dark/black version instead (it sits on a light background)
- If no downloadable logo can be found, render the company name as styled text (Calibri Bold, letter-spaced, primary color)
- Position at x=8.050", y=0.321", w=1.600", h=0.256" (adjust height proportionally to maintain aspect ratio)

### 4. Apply Branding Consistently
Every element on the slide must use the company-specific palette. Specifically verify:
- Title text, subtitle, section headers, and "Feature Concept" heading use the mapped primary color
- Bullet dots, accent lines, icon circles, stat numbers, and connector arrows use the mapped accent color
- Card backgrounds use the mapped secondary color at 15% opacity
- Footer bar uses the mapped primary color
- "WHY NOW:" label uses the mapped accent color
- Diagram labels for the center node use the mapped accent color (bold); outer nodes use charcoal

---

## Generation Workflow

When a user provides a company name and asks for a feature concept slide, follow this end-to-end workflow before writing any code.

### Step 1: Understand the Company & Current-Year Priorities
- Search for the company's latest product announcements, earnings calls, blog posts, and press releases from the current year
- Identify their core product(s), target customer, business model, and stated strategic priorities
- Note any recent launches, pivots, or investments that signal where they're headed

### Step 2: Find Gaps or Customer Complaints
- Search for customer reviews (App Store, Google Play, G2, Trustpilot, Reddit, Twitter/X)
- Look for recurring themes: what do customers love vs. what frustrates them?
- Search for `[company] complaints`, `[company] missing feature`, `[company] vs [competitor]` to surface unmet needs
- Identify 2-3 candidate pain points that are specific, measurable, and addressable with a product feature

### Step 3: Corroborate with Data
- For each candidate pain point, search for supporting data: industry reports, analyst commentary, survey results, or competitor benchmarks
- Prioritize pain points that have quantifiable evidence (e.g., "48% of consumers cite subscription fatigue")
- Select the single strongest pain point — the one with the clearest data and the most natural feature solution

### Step 4: Generate the Feature Suggestion
- Design a feature that directly addresses the selected pain point
- The feature should be:
  - **Feasible** — buildable with the company's existing technology and data
  - **Differentiated** — not something competitors already offer
  - **Measurable** — with clear KPIs that tie to business outcomes
- Define 3 KPIs that would measure success (e.g., DAU lift, churn reduction, CLV extension, CSAT improvement)
- Create a simple flow diagram concept (3 nodes: input → processing → output) that illustrates how the feature works

### Step 5: Convert to Slide-Ready Content
- **Title:** The feature name (2-3 words, descriptive)
- **Subtitle:** One sentence explaining what the feature does
- **Problem bullets (2):** Each ≤25 words, grounded in the data from Step 3
- **Solution bullets (2):** Each ≤25 words, describing the feature and its key mechanism
- **Flow diagram:** 3 labeled nodes with icons, connected by arrows
- **Output cards (3):** Concrete user-facing outcomes of the feature
- **Success Measures (3 KPIs):** Each with a projected metric and label
- **Why Now:** One sentence connecting market timing or competitive pressure to urgency

### Step 6: Apply the Template
- Follow all positions, sizes, fonts, and colors from the **Exact Object Positions** tables in this skill
- Apply the company's branding per the **Company Branding** section above
- Source and place the company logo
- Run visual QA after generation to verify no text clipping, overlaps, or misalignment

---

## Citations & Verification

Every data point on the feature concept slide must be traceable to a verifiable source. This section defines how to cite, where to display citations, and how to verify them before delivery.

### Numbering Citations on the Main Slide
- Any data point, statistic, or factual claim on the slide gets a **superscript number** appended to it (e.g., "48% of consumers cite subscription fatigue¹")
- Numbers are sequential starting at 1, assigned in reading order (top-left to bottom-right)
- Superscript numbers use the same font as the surrounding text but at **60-70% of the font size** (e.g., if body text is 10pt, the superscript is 6-7pt)
- Superscript numbers use the **accent color** to subtly stand out without distracting
- **Target/projected metrics** (e.g., "+18% Projected DAU Lift") also get a citation number — these will reference the derivation logic on the citation slide

### Citation Slide (Slide 2)
Generate a second slide that lists all citations. Follow this layout:

| Element | Position / Style |
|---------|-----------------|
| Slide background | Same as main slide (`F4F7F9`) |
| Title | "Sources" — same position as main slide title (x=0.5, y=0.181, w=5.5, h=0.49), Calibri Bold 32pt, primary color |
| Company logo | Same position as main slide (x=8.05, y=0.321) |
| Divider line | Same as main slide (x=0.5, y=1.039) |
| Citation list | x=0.7, y=1.15, w=8.6 — full width, left-aligned |
| Footer bar | Same as main slide |

#### Content Zone Constraint (CRITICAL)
All citation text, sub-bullets, and the disclaimer **must fit between y=1.15" and y=5.0"** (above the footer bar at y=5.135"). This gives a usable content height of **3.85"**. Before generating the citation slide, calculate whether content will fit. Follow this sizing cascade:

1. **Default sizes**: Citation text 9pt, sub-bullets 8pt, derivation logic 7.5pt, disclaimer 7.5pt
2. **If content exceeds 3.85"**: Reduce all citation text to 8pt, sub-bullets to 7pt, derivation logic to 7pt, disclaimer to 7pt. Reduce spacing between citations from 0.15" to 0.10".
3. **If content still exceeds 3.85"**: Reduce derivation logic to 6.5pt. Compress spacing between sub-bullets from 0.05" to 0.03".
4. **If content still exceeds 3.85"**: Split citations across two slides. Use the same header/footer/logo on slide 3. Title slide 3 as "Sources (cont.)" at 28pt.

#### Practical Layout Rules
- **Track y-position** as you place each element. After placing each citation block (number + body + URL + sub-bullets), check that the current y-position + remaining content + disclaimer height (0.35") + gap to footer (0.135") does not exceed 5.0".
- **Disclaimer always comes last** and must be fully visible above the footer. If it would overlap the footer, move it (or the last citation) to the next slide.
- **Never let any text element extend below y=5.0".** The footer bar starts at y=5.135" and text above it needs at least 0.135" of breathing room.

#### Citation List Format
Each citation is a numbered entry:

```
¹  [Author/Org]. "[Title or description of finding]." Source Name, Date. URL
     └─ Data point used: "[exact claim as it appears on the slide]"

²  [Author/Org]. "[Title or description of finding]." Source Name, Date. URL
     └─ Data point used: "[exact claim as it appears on the slide]"

³  DERIVED METRIC: +18% Projected DAU Lift
     └─ Source: [cite the base data used]
     └─ Logic: [explain step-by-step how the target was derived]
     └─ Example: "Calendar integration features in comparable apps (Oura × Google Calendar)
        showed 15-22% DAU lift in first 90 days (Source: [X]). Midpoint of 18% applied."
```

#### Formatting Rules for Citation Slide
- **Citation number**: Calibri Bold, accent color (size per cascade above)
- **Citation text**: Calibri Light, `2D3436` (size per cascade above)
- **Sub-bullets** (data point used, derivation logic): Calibri Light, `2D3436`, indented 0.3" from citation text (size per cascade above)
- **Sub-bullet prefix**: Use "└─" in secondary color (`A3BAC3`)
- **URLs**: Calibri Light, accent color, no underline (1pt smaller than citation text)
- **Spacing**: 0.10–0.15" between citations, 0.03–0.05" between sub-bullets (tighten as needed to fit)
- **Max content bottom**: y=5.0" — nothing renders below this line

### Verification Workflow (Mandatory Before Delivery)

After generating both slides, run this verification loop before presenting the final output:

#### Step 1: Re-retrieve each source
- For every citation that references a URL, **re-search or re-fetch the source** to confirm the data point is still accessible and accurate
- If the source is no longer available or the data point cannot be found at that URL, flag it and search for an alternative source
- If no alternative source can be found, remove the data point from the slide and adjust the content accordingly

#### Step 2: Verify derived/target metrics
- For every KPI or projected metric (e.g., "+18% DAU Lift"), confirm that:
  1. The base data it was derived from is verified in Step 1
  2. The derivation logic is sound and clearly documented on the citation slide
  3. The projection is conservative and defensible — a hiring manager should not be able to easily poke holes in it
- If the derivation logic relies on assumptions, state them explicitly as part of the sub-bullet

#### Step 3: Cross-check slide content
- Read through every text element on the main slide
- Confirm every data point has a corresponding citation number
- Confirm every citation number on the main slide has a matching entry on the citation slide
- Confirm no citation is orphaned (listed on citation slide but not referenced on main slide)

#### Step 4: Flag confidence levels
On the citation slide, after the last citation, add a brief note:

```
─────────────────────────────────
Note: Metrics marked as "Projected" or "Target" are estimates derived from
publicly available data and comparable benchmarks. They are not guarantees
and are intended to illustrate measurement approach, not predict outcomes.
```

This disclaimer uses Calibri Light 7pt, secondary color (`A3BAC3`), left-aligned, positioned 0.10" below the last citation. A thin secondary-colored line (0.5pt) separates the disclaimer from the citations above it. **The bottom edge of the disclaimer text box must not exceed y=5.0".** If it would, move the last citation(s) to a continuation slide and place the disclaimer on whichever slide has room.
