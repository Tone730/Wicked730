# Design & UI patterns

## Principles
- Hierarchy first: size, weight, spacing, color — in that order. One primary action per screen.
- Spacing system (4/8pt grid), consistent radii, limited palette with semantic tokens (bg/surface/text/muted/border/accent).
- Dark + light themes from tokens, never hard-coded grays; check contrast (WCAG AA 4.5:1 body text).
- Typography: one family, 4-6 sizes, line-height 1.4-1.6 body; tabular numbers for data.

## Components
- Buttons: primary/secondary/ghost/danger; loading + disabled states; hit target >=40px.
- Forms: labels always visible, inline validation, error summary, preserve input on failure.
- Tables: sticky header, sort/filter, empty state, pagination or virtualization for big sets.
- Feedback: toasts for transient, inline for field errors, skeletons over spinners for content.
- Empty states teach the next action; error states say what happened + how to recover.

## Layout
- Responsive: mobile-first breakpoints, fluid type, container queries where supported.
- Density modes for pro tools (compact/comfortable); docking panels for IDE-class apps.
- Motion: 150-250ms, ease-out, respect prefers-reduced-motion; animate transform/opacity only.

## Design-to-code
- Tokens -> CSS variables; Figma variables map 1:1 to theme tokens.
- Icons: one set (Lucide/Iconify), consistent stroke; images: modern formats, lazy load, alt text.
- Screenshot-to-code: extract layout grid + tokens first, components second, pixels last.
