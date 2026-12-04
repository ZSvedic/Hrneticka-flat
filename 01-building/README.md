# 01-building: architect and engineer documents

The building as designed. Site photos (`02-as-built`) beat these; these beat old files and the catalogue.

## Files
| File | What |
|---|---|
| `Architect-plan.pdf` / `.png` | Architect plan of the flat, vector, 1:50 |
| `Electrical-installation-plan.png` | Electrical plan of the flat (Mapa III p. 56): every light and socket |
| `Areas-flat.png` | Room areas |
| `Mapa-1-floors-section.png` | Section through the floors |
| `Garages-basement.pdf` | Basement garages |
| [`journal.md`](journal.md) | Why things are as they are: decisions, options not chosen, facts checked once |
| `private-building-docs` → `../private/building-docs/` (git-ignored) | Top-floor plan, Mapa 1 extract (technical description, layers, site plan, sections, façades), Mapa III extract (p. 1 = orig. p. 22 technical text, p. 2 = p. 56 plan, pp. 3–4 = pp. 61–62 boards, p. 5 = p. 74 legend), layer screenshots, building permit p. 1. Untrimmed originals: Drive `Building-docs/` |

## Room names
| Architect's name | Canonical name |
|---|---|
| Kuhinja i dnevni boravak | Living room |
| Hodnik | Hall and Corridor |
| Spavaća soba 1 | Master bedroom |
| Kupaonica 2 | Master bathroom |
| Kupaonica | Guest bathroom |
| Spavaća soba 2 | Guest room |
| Spavaća soba 3 | Kid room |
| Praonica | Technical room |
| Terasa 9 | Terrace |
| Terasa 10 | Balcony |

## Known errors in the documents
- **Guest bathroom door:** north wall, from the hall, 70 wide (plans: east wall).
- **Living → terrace door:** 300×240, two panels (plan: three).
- **Light points:** the count differs from the plan (`02-as-built/README.md`), but the Living room points (kitchen, living, dining) match; check the plan before asking for a site measurement.
- **Switch boxes:** neutral not specified (Mapa III p. 22). Decided: every switch box gets one ([smart home](../05-works/smart-home.md#how-it-is-built)).

## Coordinates (tool data: PDF points → model cm, y south; anchor = Living room NE inner corner 1464.71, 305.88)
- Architect plan PDF: `pt_x = 843.6 + (x − 1464.71)·0.56693`, `pt_y = 207.7 + (y − 305.88)·0.56693` (rechecked on the cropped PDF 2026-11-30).
- Electrical plan (Mapa III p. 56, rotation 0): `x = 32.08 + (Y − 595.08)/0.28346`, `y = 296.88 + (621.36 − X)/0.28346`.
- Plan north (up, −y) points to bearing 25°.
