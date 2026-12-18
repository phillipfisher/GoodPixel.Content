# Good Pixel content standards

## Artwork
- All-ages, welcoming and relaxing. No sexual, violent, hateful, frightening, substance-related, political persuasion, or otherwise inappropriate themes. Avoid real people, private photographs or identifying details. Original subjects and assets; no third-party franchises, trademarked logos, existing game levels or copied artwork. No imitating a specific living artist or game's distinctive proprietary assets.
- Use rights-cleared original illustrations or artwork generated for the project with appropriate rights; keep source/prompt/tool/author/license records for review. Do not assume a web image is licensed, and never claim rights are verified if they are not. If rights or redistribution under the existing repository license are unclear, exclude the candidate.
- Compose colorful, recognizable imagery: strong silhouettes, appealing compositions, distinct palette, appropriate level of detail. A 16x16 icon must be recognizable at native size; expert pieces should reward longer play with rich detail, not visual noise. Actual palette colors must be distinguishable and used.
- Favor variety in composition, palette and subject. Don't mass-produce near-identical variations. Intentional difficulty variants are allowed only if they are distinctly useful and explicitly disclosed.
- Transparent backgrounds are allowed; ensure the playable area is sufficient. Do not leave accidental halos, tiny stray islands or blurry/smeared pixels. Avoid significant oversize warnings unless the owner has approved the mobile compatibility budget.

## U.S. seasonal and calendar editorial policy

Good Pixel should feel timely, much like a family-friendly American store that changes its decorations ahead of a holiday. This policy applies on every day that Dot, ChatGPT, Copilot or another content agent produces new artwork; it does not authorize a daily schedule or change the owner's requested batch size.

### Daily allocation

- Plan **50% seasonal/timely and 50% evergreen** for each production day, not merely as a weekly average. For an even count, use exactly half; for an odd count, round to the nearest feasible split and alternate which half gets the extra puzzle across production days when practical (e.g. 5 → 3/2 or 2/3). For several batches on one day, balance the day's combined output. An explicit owner-requested special collection can override the mix.
- Timely puzzles depict an actual current or upcoming U.S. holiday, seasonal activity, or positive family-friendly cultural event. Evergreen puzzles can be enjoyed independently of the current calendar. Keep both halves varied in subject, category, style and difficulty; use the existing difficulty mix, inventory gaps and duplicate rules.
- Apply the mix when generating artwork and aim to preserve it in accepted packages after review. Replace rejected candidates in their intended half when feasible; never sacrifice quality, rights, validation or suitability just to make quota. If no suitable holiday/event is available, use current-season or next-season activities. If the target still cannot be met, use safe evergreen subjects and explain the shortfall.

### Calendar planning

1. At the start of each production day, establish the actual U.S. calendar date using the owner's known U.S. time zone (otherwise U.S. Central time). Look at the current season, holidays and events over the next 21–28 days. Verify the current year's moving holiday dates and changing event schedules using reliable calendar/official sources when necessary; do not guess. If current information is unavailable, use known fixed-date holidays or seasonal subjects rather than unverified events. Record the date and relevant dates/sources used in the planning notes.
2. Prioritize celebrations that are underway or about to happen, allowing time for artwork review and publication. Use a natural retail-style lead-in: ordinarily begin around 2–4 weeks ahead, and favor the next relevant celebration rather than making art for a distant holiday. For example, begin Christmas-focused production the day after U.S. Thanksgiving, keep winter and New Year's themes in the mix as they approach, and shift focus after Christmas. Start spring/Easter imagery ahead of Easter, Halloween imagery before Halloween, and Thanksgiving imagery after Halloween. Don't produce a large batch about a holiday that just ended unless the owner requests it; multi-day observances remain timely through their end. Published puzzles remain available and immutable year-round.
3. Consider multiple upcoming celebrations and broad seasonal themes instead of spending every day's timely half on a single motif. Check the published inventory and pending PRs first; avoid flooding the collection with near-identical holiday objects. Use accurately relevant tags (e.g. `christmas`, `winter`, `easter`, `back-to-school`) and the best existing category. A snow-covered fox can be Animals, not necessarily Holidays; do not add new categories or package fields to track this policy.

### Illustrative U.S. calendar

The examples are planning prompts, not fixed annual quotas or an exhaustive calendar. Use the actual date and season.

| Period / occasion | Family-friendly puzzle ideas |
|---|---|
| New Year / winter | Confetti, clocks, snowy cabins, mittens, snowmen, ice skating |
| Valentine's Day / late winter | Hearts, flowers, chocolates, friendly animals |
| St. Patrick's Day / early spring | Clovers, rainbows, green gardens, whimsical pots of gold (no alcohol) |
| Easter / spring | Painted eggs, baskets, chicks, lambs, lilies, crosses, empty tomb or other gentle traditional Easter imagery (no graphic crucifixion) |
| Passover / spring | Traditional Seder table, matzah, flowers, respectful holiday symbols |
| Mother's Day / Father's Day / graduation | Flowers, cards, crafts, family outings, graduation caps |
| Memorial Day / Independence Day / summer | Flags, remembrance flowers, stars, picnic scenes, fireworks in the sky, beaches, camping (no weaponry or partisan messaging) |
| Late summer / fall | Back-to-school supplies, apples, changing leaves, harvest, pumpkins, cozy autumn scenes |
| Halloween / Thanksgiving | Friendly costumes, pumpkins, candy, cornucopias, harvest tables, turkeys (no horror, gore or hunting) |
| Christmas / Hanukkah / winter | Nativity scenes, Advent candles, trees, ornaments, stars, menorahs, dreidels, snow and cozy homes |

Traditional religious holidays commonly observed in the United States are welcome, including Christmas, Easter, Hanukkah and Passover, as well as other widely observed celebrations (such as Eid or Diwali) when timely. Recognizable devotional symbols and gentle traditional holiday scenes are allowed; portray traditions respectfully and accurately, without ridicule, hostility, sectarian arguments, graphic violence or attempts to persuade players about religion. Secular and religious holiday imagery can coexist naturally.

Other suitable cultural moments include the start of a school year, gardening season, spring blooms, local fairs, summer vacation, harvest season and major sports seasons or events using generic original imagery (no team names, logos, branded trophies, celebrity likenesses or other protected assets).

### Editorial exclusions

Keep this an all-ages coloring game, not a vehicle for controversy or advocacy. Do not make puzzles themed around partisan politics, politicians, elections or political campaigns, polarizing ideological or social controversies (including LGBTQ-related advocacy or disputes and abortion), guns/firearms, weapons, hunting, violence, war, sensational tragedies, protests or inflammatory news. Also avoid alcohol, drugs, sexual content and otherwise inappropriate themes. Neutral patriotic holiday imagery and respectful, non-political religious holiday imagery are welcome. Ordinary depictions of people and families are welcome; the exclusions concern the puzzle's theme or messaging, not the identity of people depicted. Never demean, stereotype or target a group. If a trending event would require divisive messaging or unsafe imagery, skip it and choose a cheerful seasonal alternative.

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
