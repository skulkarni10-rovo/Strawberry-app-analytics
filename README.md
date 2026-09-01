# Strawberry-app-analytics
Strawberry app analytics

## MOBL-14 responsive support baseline

This project now uses the following responsive baseline for tablets and other device sizes.

### Supported viewport widths

- **Mobile:** `320px` to `767px`
- **Tablet (portrait + landscape):** `768px` to `1024px`
- **Small desktop / large tablet landscape:** `1025px` to `1280px`
- **Desktop:** `1281px+`

### Target device matrix

| Device | Resolution (CSS px) | Orientation | Browser |
| --- | --- | --- | --- |
| iPad Mini (6th gen) | 744x1133 | Portrait + Landscape | Safari (latest) |
| iPad Air (5th gen) | 820x1180 | Portrait + Landscape | Safari (latest) |
| iPad Pro 11" | 834x1194 | Portrait + Landscape | Safari (latest) |
| Galaxy Tab S8 | 800x1280 | Portrait + Landscape | Chrome (latest) |
| Surface Go 3 | 912x1368 | Portrait + Landscape | Edge (latest) |

### Responsive behavior requirements

- Navigation remains visible and usable at tablet widths without overlapping page content.
- Tables/lists must support horizontal scrolling when content overflows instead of clipping.
- Modals must fit within viewport height and allow internal scrolling.
- Primary touch targets must be at least `44x44px`.
- Text remains readable at `200%` zoom without content loss or blocked interactions.

### Validation checklist

- Verify all primary pages at `768px`, `820px`, `1024px`, and `1280px` widths.
- Verify portrait and landscape orientation for each tablet in the matrix.
- Confirm keyboard and touch interactions for navigation, filters, tables, and dialogs.
- Add/maintain responsive UI test coverage for tablet breakpoints where automated UI tests exist.
