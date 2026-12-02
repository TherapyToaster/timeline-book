# Therapy Toaster: KDP Cover-Wrap Spec (checked 2026-10-26)

Trim: 6" x 9". All covers: one PDF containing back + spine + front, 300 dpi, flattened, fonts embedded, no crop marks, no color profiles/spot colors. Recommended file size is 40MB or less; files over 650MB won't convert.

## Paperback  (source: https://kdp.amazon.com/en_US/help/topic/G201953020)
- Bleed: 0.125" on top, bottom, and outside edges.
- Cover width  = 0.125 + 6 (back) + spine + 6 (front) + 0.125 = **12.25" + spine**
- Cover height = 0.125 + 9 + 0.125 = **9.25"** (2775 px)
- Spine width per page:
  | Paper | in/page | mm/page |
  |---|---|---|
  | B&W white | 0.002252 | 0.0572 |
  | B&W cream | 0.0025 | 0.0635 |
  | Premium color | 0.002347 | 0.0596 |
  | Standard color | 0.002252 | 0.0572 |
- Spine text only if the book has more than 79 pages. Keep 0.0625" clearance from the spine folds. The spine can shift up to 0.125", so avoid hard edges on the spine.
- Front/back text must sit at least 0.125" inside the trim. The cover calculator's safe area is about 0.25" (≈0.375" from the bleed edge). Minimum text size is 7 pt.
- Barcode: KDP auto-places a 2" x 1.2" box at the lower right of the back cover. Keep that area clear.
- Worked example (300 dpi):
  - 200 pp white: spine 0.4504" → 12.7004" x 9.25" = **3810 x 2775 px**
  - 200 pp cream: spine 0.5" → 12.75" → **3825 x 2775 px**
  - 300 pp white: 0.6756" → 3878 x 2775 px
  - 300 pp cream: 0.75" → 3900 x 2775 px

## Hardcover (case laminate)  (source: https://kdp.amazon.com/en_US/help/topic/GDTKFJPNQCBTMRV6)
- Wrap: art extends **0.51" (15 mm)** past the front/back cover edges (top, bottom, outside) to fold around the boards.
- Safe text/images: **0.635" (16 mm)** from the outside edge (0.125" inside the margin line).
- Hinge: a **0.4" (10 mm)** no-text zone between the spine and each cover's safe area.
- Barcode, if supplied: 2" x 1.2", at least 0.76" from the bottom and at least 0.25" from the hinge. Otherwise KDP places it at the lower right of the back cover.
- Spine with headbands for books over 120 pages. KDP's help page gives **no per-page formula** for hardcover spine width. It comes from the page-count table in KDP's cover calculator/template generator (https://kdp.amazon.com/cover-calculator), so generate the template once the page count is final.
- Approximate size = (0.51 + 6 + hinge/board allowances + spine + 6 + 0.51) x (0.51 + 9 + 0.51), i.e. about 10.02" tall. Use the calculator template for exact numbers.

## eBook  (source: https://kdp.amazon.com/en_US/help/topic/G200645690)
JPEG/TIFF, ideal size 1600 x 2560 px (ratio 1.6:1), RGB, under 50MB, with minimal compression. → `ebook_cover.jpg` is done.

## Build steps once the page count is known
1. Run the KDP cover calculator (trim 6x9, ink, paper, page count) and download the PNG template.
2. Front = `front_final_print.png`. Place it right-aligned at the outside bleed edge. Its 19 px of bleed on the spine side lies under the spine; the black background continues there.
3. Fill the spine and back with black. Add spine text (Rubik Wet Paint yellow "THERAPY TOASTER" + "COTY LAKE") only if the book has more than 79 pages.
4. Keep the back cover's barcode area clear. Export a flattened PDF at 300 dpi.
