# Good Pixel content standards

## Artwork
- All-ages, welcoming and relaxing. No sexual, violent, hateful, frightening, substance-related, political persuasion, or otherwise inappropriate themes. Avoid real people, private photographs or identifying details. Original subjects and assets; no third-party franchises, trademarked logos, existing game levels or copied artwork. No imitating a specific living artist or game's distinctive proprietary assets.
- Use rights-cleared original illustrations or artwork generated for the project with appropriate rights; keep source/prompt/tool/author/license records for review. Do not assume a web image is licensed, and never claim rights are verified if they are not. If rights or redistribution under the existing repository license are unclear, exclude the candidate.
- Compose colorful, recognizable imagery: strong silhouettes, appealing compositions, distinct palette, appropriate level of detail. A 16x16 icon must be recognizable at native size; expert pieces should reward longer play with rich detail, not visual noise. Actual palette colors must be distinguishable and used.
- Favor variety in composition, palette and subject. Don't mass-produce near-identical variations. Intentional difficulty variants are allowed only if they are distinctly useful and explicitly disclosed.
- Transparent backgrounds are allowed; ensure the playable area is sufficient. Do not leave accidental halos, tiny stray islands or blurry/smeared pixels. Avoid significant oversize warnings unless the owner has approved the mobile compatibility budget.

## Categories and difficulty
Use exact allowed category names from categories.json. One category per puzzle, tags cross-reference other subjects. Titles short, unique and descriptive; tags lowercase, accurate, no keyword stuffing. Avoid unjustified claims or brand names. Use normal titles rather than adding the difficulty name everywhere.
   
| Tier | Normal generator preset | Goal |
|---|---:|---|
| Beginner | 16×16 / max 5 colors | Simple, identifiable icon/character |
| Easy | 32×32 / max 12 | Clear subject, simple backdrop |
| Medium | 64×64 / max 24 | Interesting composition and moderate detail |
| Hard | 128×128 / max 40 | More textured scenes and details |
| Expert | 256×256 / max 75 | Rich imagery and substantial coloring time |

The actual computed difficulty from the generator is authoritative; requested difficulty is only a preset. Rectangular custom packages are supported; stay within 256 per side and 100 colors unless specifically approved. If a mismatch appears, adjust art/settings or accept the actual tier in the report. Never mislabel or invent colors.

Suggested themes: animals, fantasy creatures (original), food, holidays, landscapes/flowers, ocean life, places, sky/space, sports and vehicles. Mix styles (deliberate pixel art, clean illustrated scenes, rich detailed images) while making the final pixel grid readable. Prefer user-specific requests or identified inventory gaps.

## Human review
Review every accepted candidate's actual solution and numbered preview — not just the original art. Check warnings (near-identical colors, isolated cells, dominant color, mostly transparent, difficulty mismatch, compatibility). Inspect actual package metadata and preview. Run duplicates against current official puzzles and other candidates, investigate matches. Remove rejected files from staging only; keep official files unchanged. Record provenance, warnings and intentional variants per candidate in PR body. Human owner must approve and merge; CI cannot determine rights or artistic quality.
