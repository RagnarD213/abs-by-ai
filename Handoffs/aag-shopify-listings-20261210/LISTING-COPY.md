# Shop Listing Copy: All American Greens & ACV Detox Gummies

Final, compliance-checked listing copy for `shop.sixpackabs.com` (and the `sixpackabs.com` homepage supplements row). Matches the exact schema, length, and factual tone of the live SixPackAbs.com supplement listings (`tools/products.json`, `tools/gen.py`, `snippets/pd.liquid`, `tools/products-import.csv`, and `sixpackabs/theme/sixpackabs-child/inc/render.php`).

**Confirmed pricing (Dan, 2026-12-10):**
- **All American Greens (`all-american-greens`):** 1 tub `$97.00` | 3 tubs `$267.00` | 6 tubs `$483.00`
- **ACV Detox Gummies (`acv-detox-gummies`):** 1 bottle `$49.00` | 3 bottles `$135.00` | 6 bottles `$244.00`
- **Eternal Burn AM & Eternal Burn PM (existing listings updated to match Upsell 2 anchor):** 1 bottle `$67.00` | 3 bottles `$184.00` | 6 bottles `$334.00`

---

## 1. All American Greens (`all-american-greens`, Rocktomic ROC937)

### 1.1 `tools/products.json` Entry

```json
{
 "id": "all-american-greens",
 "no": "07",
 "name": "All American Greens",
 "supplier": "Organic Greens",
 "kind": "tub",
 "goal": "Greens powder",
 "descriptor": "Greens powder · one watermelon scoop in cold water",
 "short": "Organic greens powder",
 "count": "30 servings · 342 g tub",
 "price": "$97",
 "lead": "6,000 mg organic wheat grass powder and 1,000 mg organic spirulina with 29 additional ingredients in a watermelon drink you mix in cold water.",
 "claims": [
  "6,000 mg organic wheat grass powder per scoop",
  "1,000 mg organic spirulina per scoop"
 ],
 "extras": [
  "Watermelon flavor, sweetened with stevia",
  "31 ingredients with individual amounts listed"
 ],
 "table": [
  [
   "Organic Wheat Grass",
   "6,000 mg"
  ],
  [
   "Organic Spirulina",
   "1,000 mg"
  ],
  [
   "Full Formula",
   "31 total"
  ]
 ],
 "basis": "Per 1 scoop (11.4 g) · 30 servings · Net Wt 12.06 oz (342 g)",
 "notes": [
  "Triticum aestivum L. leaf powder.",
  "Organic spirulina plant powder.",
  "29 additional greens, fruit powders, plant fibers and Lactobacillus acidophilus."
 ],
 "use": "Mix 1 scoop into 8 to 12 ounces of cold water, stir or shake until dissolved, and drink.",
 "steps": [
  [
   "Scoop",
   "One scoop (11.4 g)."
  ],
  [
   "Mix",
   "Add to 8 to 12 ounces of cold water and stir or shake until dissolved."
  ],
  [
   "Drink",
   "Once a day. One tub is 30 servings."
  ]
 ],
 "serving": "1 Scoop (11.4 g)",
 "servings": "30",
 "facts": [
  [
   "Organic Wheat Grass Powder",
   "Triticum aestivum L. (leaf)",
   "6,000 mg",
   "**",
   ""
  ],
  [
   "Organic Spirulina",
   "Athrospira platensis (plant)",
   "1,000 mg",
   "**",
   ""
  ],
  [
   "Acerola Juice Powder",
   "std. to contain 25% of Vitamin C",
   "10 mg",
   "**",
   ""
  ],
  [
   "Beet Root Juice Powder",
   "Beta vulgaris",
   "10 mg",
   "**",
   ""
  ],
  [
   "Blueberry Powder",
   "Vaccinium angustifolium (fruit)",
   "10 mg",
   "**",
   ""
  ],
  [
   "Cherry Juice Powder",
   "Cerasus pseudocerasus (fruit)",
   "10 mg",
   "**",
   ""
  ],
  [
   "Guar Gum Powder",
   "",
   "10 mg",
   "**",
   ""
  ],
  [
   "Fibersol® 2",
   "Maltodextrin",
   "10 mg",
   "**",
   ""
  ],
  [
   "Oat Flour",
   "",
   "10 mg",
   "**",
   ""
  ],
  [
   "Organic Carrot Powder",
   "Daucus carota L (root)",
   "10 mg",
   "**",
   ""
  ],
  [
   "Organic Pomegranate Juice Powder",
   "Punica granatum (fruit)",
   "10 mg",
   "**",
   ""
  ],
  [
   "Red Raspberry Seed Powder",
   "Rubus idaeus",
   "10 mg",
   "**",
   ""
  ],
  [
   "Acai Berry Juice Powder",
   "Euterpe oleracea (fruit)",
   "5 mg",
   "**",
   ""
  ],
  [
   "Apple Pectin",
   "",
   "5 mg",
   "**",
   ""
  ],
  [
   "Artichoke Extract",
   "Cynara scolymus (leaf)",
   "5 mg",
   "**",
   ""
  ],
  [
   "Cabbage Powder",
   "",
   "5 mg",
   "**",
   ""
  ],
  [
   "Flaxseed Powder",
   "Linum usitatissimum",
   "5 mg",
   "**",
   ""
  ],
  [
   "Mango Juice Powder",
   "Mangifera indica",
   "5 mg",
   "**",
   ""
  ],
  [
   "Organic Alfalfa Grass Powder",
   "Medicago sativa (leaf)",
   "5 mg",
   "**",
   ""
  ],
  [
   "Organic Apple Powder",
   "",
   "5 mg",
   "**",
   ""
  ],
  [
   "Organic Barley Grass Powder",
   "Hordeum vulgare",
   "5 mg",
   "**",
   ""
  ],
  [
   "Organic Broccoli Sprout Powder",
   "Brassica oleracea var. italica",
   "5 mg",
   "**",
   ""
  ],
  [
   "Organic Chlorella Powder",
   "Chlorella Vulgaris (whole algae)",
   "5 mg",
   "**",
   ""
  ],
  [
   "Organic Kale Powder",
   "Brassica oleracea var. sabellica (leaf)",
   "5 mg",
   "**",
   ""
  ],
  [
   "Organic Tomato Powder",
   "",
   "5 mg",
   "**",
   ""
  ],
  [
   "Papaya",
   "as Carica papaya fruit",
   "5 mg",
   "**",
   ""
  ],
  [
   "Parsley Leaf Powder",
   "Petroselinum crispum",
   "5 mg",
   "**",
   ""
  ],
  [
   "Pineapple Juice Powder",
   "Ananas comosus (fruit)",
   "5 mg",
   "**",
   ""
  ],
  [
   "Spinach Powder",
   "Brassica oleracea acephala (leaf)",
   "5 mg",
   "**",
   ""
  ],
  [
   "Watermelon Juice Powder",
   "Citrullus Lanatus",
   "5 mg",
   "**",
   ""
  ],
  [
   "Lactobacillus acidophilus",
   "",
   "1 mg",
   "**",
   "thick"
  ]
 ],
 "foot": "** Daily Value (DV) not established. Fibersol® 2 is a registered trademark of ADM/Matsutani LLC. Sweetly Stevia® is a registered trademark of Sweetly Stevia® Ltd.",
 "other": "Sweetly Stevia®, Silicon Dioxide, Malic Acid, Naturally Flavored, Citric Acid, Stevia Leaf Extract.",
 "allergen": "Contains: Wheat. This product is produced in a facility that also processes milk, eggs, fish, shellfish, tree nuts, peanuts, soy, wheat, and may contain trace amounts of all ingredients.",
 "warning": "WARNING: For use by healthy adults only, not recommended for persons under the age of 18. Do not use if you are pregnant or nursing. Seek advice from a healthcare professional before taking if you have any preexisting medical condition to ensure it is safe to take this product. In case of accidental overdose, contact a poison control center immediately. KEEP OUT OF THE REACH OF CHILDREN.",
 "images": [
  "scene-aag-center.jpg",
  "greens-drink.jpg",
  "greens-scoop.jpg",
  "label-all-american-greens.png"
 ],
 "unit": "tub",
 "flag": "3-month supply",
 "blurb": "One watermelon-flavored scoop contains 6,000 mg of organic wheat grass powder, 1,000 mg of organic spirulina and 29 additional ingredients.",
 "lines": [
  "All American",
  "Greens"
 ],
 "public_kicker": "Greens powder"
}
```

**Shopify supply variants (for CSV / Shopify Admin):**
- Option1 Name: `Supply` | Vendor: `SixPackAbs.com` | Type: `Greens powder` | Tags: `no-07`
- `1 tub` | SKU: `SPA-07-1` | Price: `97.00`
- `3 tubs` | SKU: `SPA-07-3` | Price: `267.00`
- `6 tubs` | SKU: `SPA-07-6` | Price: `483.00`

### 1.2 Shopify Body (HTML) One-Liner

```html
<p>6,000 mg organic wheat grass powder and 1,000 mg organic spirulina with 29 additional ingredients in a watermelon drink you mix in cold water.</p>
```

### 1.3 SEO Page Title & Meta Description

- **SEO Title:** `All American Greens | SixPackAbs.com`
- **SEO Description:** `6,000 mg organic wheat grass powder and 1,000 mg organic spirulina with 29 additional ingredients in a watermelon drink you mix in cold water.`

### 1.4 Image Alt Texts

Follows the 5-image tub convention from `electro-creatine` in `tools/gen.py` (if only 4 images are uploaded without a separate scoop shot, drop position 4 and put the label in position 4):

| Position | Proposed Shopify Theme Asset Filename | Image Alt Text |
| :--- | :--- | :--- |
| 1 | `pm-all-american-greens-1.png` | `All American Greens tub` |
| 2 | `pm-all-american-greens-2.jpg` | `All American Greens on a limestone counter` |
| 3 | `pm-all-american-greens-3.jpg` | `All American Greens watermelon drink` |
| 4 | `pm-all-american-greens-4.jpg` | `All American Greens scoop` |
| 5 | `pm-all-american-greens-5.jpg` | `All American Greens label` |

### 1.5 WordPress Homepage Row Entry (`spa_shop_products()` in `inc/render.php`)

```php
array( 'handle' => 'all-american-greens', 'goal' => 'Greens powder', 'name' => 'All American Greens', 'price' => '$97' ),
```

### 1.6 Flags for Dan (All American Greens)

1. **Flavor mismatch (Watermelon vs. Strawberry Watermelon):** Dan's approved tub label (`aag-web-front.png`) and the funnel say **Watermelon**, while Rocktomic supplier template `ROC937-label.png` says **Strawberry Watermelon**. This copy uses **Watermelon**; confirm the production tub flavor matches before launch.
2. **Mixing directions wording:** `use` uses the exact funnel wording (`"Mix 1 scoop into 8 to 12 ounces of cold water, stir or shake until dissolved, and drink."`), whereas `ROC937-label.png` prints `"As a dietary supplement, take one (1) scoop with 8-12 fl oz of water."`
3. **Supplier label botanical typos (transcribed verbatim):** `ROC937-label.png` prints `Athrospira platensis` (missing the first `r` in *Arthrospira*) for Organic Spirulina, and prints `(Brassica oleracea acephala) (leaf)` (the botanical name for kale/collards rather than spinach) on the Spinach Powder row. Kept verbatim to match the supplier label; confirm whether to keep verbatim or have Rocktomic correct the print label.
4. **No Calories line on supplier panel:** `ROC937-label.png` does not list Calories, Carbohydrates, or Sugars in Supplement Facts, so none are included here.
5. **Tub front artwork wording:** The text copy never uses the word "detox," but Dan's approved front tub artwork (`aag-web-front.png`) prints `DETOX GREENS POWDER` on the label itself. Flagging in case Google Ads image checks review product packaging text on the store page.
6. **Pack prices (confirmed by Dan, 2026-12-10):** 1 tub `$97.00`, 3 tubs `$267.00`, 6 tubs `$483.00`.

---

## 2. ACV Detox Gummies (`acv-detox-gummies`, Rocktomic ROC930)

### 2.1 `tools/products.json` Entry

```json
{
 "id": "acv-detox-gummies",
 "no": "08",
 "name": "ACV Detox Gummies",
 "supplier": "Apple Cider Vinegar Gummies",
 "kind": "bottle",
 "goal": "Apple cider vinegar gummies",
 "descriptor": "Apple cider vinegar, folate and B12 gummies",
 "short": "Apple cider vinegar, folate and B12",
 "count": "60 gummies · 30 servings",
 "price": "$49",
 "lead": "1,000 mg apple cider vinegar with folate, vitamin B12, pomegranate and beet juice powders in two apple-flavored gummies once a day.",
 "claims": [
  "1,000 mg apple cider vinegar per two-gummy serving",
  "Contains 400 mcg DFE folate and 2 mcg vitamin B12"
 ],
 "extras": [
  "Natural apple flavor",
  "24 calories per two-gummy serving"
 ],
 "table": [
  [
   "Apple Cider Vinegar",
   "1,000 mg"
  ],
  [
   "Folate",
   "400 mcg DFE"
  ],
  [
   "Vitamin B12",
   "2 mcg"
  ]
 ],
 "basis": "Per 2 gummies · 60 gummies · 30 servings",
 "notes": [
  "From Malus pumila fruit.",
  "Includes 240 mcg folic acid.",
  "As cyanocobalamin."
 ],
 "use": "As a dietary supplement, take two (2) gummies once a day.",
 "steps": [
  [
   "Two gummies",
   "Once a day."
  ],
  [
   "Any time",
   "Chew two apple-flavored gummies with no mixing required."
  ],
  [
   "30 days",
   "60 gummies per bottle."
  ]
 ],
 "serving": "2 Pieces",
 "servings": "30",
 "facts": [
  [
   "Calories",
   "",
   "24",
   "",
   ""
  ],
  [
   "Total Carbohydrates",
   "",
   "6 g",
   "2%",
   ""
  ],
  [
   "Sodium",
   "as sodium Citrate",
   "12 mg",
   "<1%",
   ""
  ],
  [
   "Sugar",
   "",
   "4 g",
   "**",
   ""
  ],
  [
   "Included Added Sugars",
   "",
   "4 g",
   "8%",
   "thick"
  ],
  [
   "Folate",
   "240 mcg Folic Acid",
   "400 mcg DFE",
   "70%",
   ""
  ],
  [
   "Vitamin B12",
   "as Cyanocobalamin",
   "2 mcg",
   "83%",
   "thick"
  ],
  [
   "Apple Cider Vinegar",
   "Malus pumila mill (Fruit)",
   "1,000 mg",
   "**",
   ""
  ],
  [
   "Pomegranate Juice Powder",
   "Punica granatum L. (Fruit)",
   "80 mcg",
   "**",
   ""
  ],
  [
   "Beet Juice Powder",
   "Beta vulgaris L (root)",
   "80 mcg",
   "**",
   "thick"
  ]
 ],
 "foot": "*Percent Daily Value is based on a 2,000 calorie diet. ** Daily Value (DV) not established.",
 "other": "Glucose Syrup, Sugar, Glucose, Pectin, Citric Acid, Natural Apple Flavour, Vegetable Oil (contains Carnauba wax), Purple Carrot Juice Concentrate, B-Carotene.",
 "allergen": "",
 "warning": "",
 "images": [
  "scene-acv-center.jpg",
  "acv-gummies.jpg",
  "label-acv-detox-gummies.png"
 ],
 "unit": "bottle",
 "flag": "3-month supply",
 "blurb": "Two apple-flavored gummies contain 1,000 mg of apple cider vinegar, 400 mcg DFE of folate and 2 mcg of vitamin B12, plus pomegranate and beet juice powders.",
 "lines": [
  "ACV Detox",
  "Gummies"
 ],
 "public_kicker": "Apple cider vinegar gummies"
}
```

**Shopify supply variants (for CSV / Shopify Admin):**
- Option1 Name: `Supply` | Vendor: `SixPackAbs.com` | Type: `Apple cider vinegar gummies` | Tags: `no-08`
- `1 bottle` | SKU: `SPA-08-1` | Price: `49.00`
- `3 bottles` | SKU: `SPA-08-3` | Price: `135.00`
- `6 bottles` | SKU: `SPA-08-6` | Price: `244.00`

### 2.2 Shopify Body (HTML) One-Liner

```html
<p>1,000 mg apple cider vinegar with folate, vitamin B12, pomegranate and beet juice powders in two apple-flavored gummies once a day.</p>
```

### 2.3 SEO Page Title & Meta Description

- **SEO Title:** `ACV Detox Gummies | SixPackAbs.com`
- **SEO Description:** `1,000 mg apple cider vinegar with folate, vitamin B12, pomegranate and beet juice powders in two apple-flavored gummies once a day.`

### 2.4 Image Alt Texts

Follows the 4-image bottle convention from `tools/gen.py`:

| Position | Proposed Shopify Theme Asset Filename | Image Alt Text |
| :--- | :--- | :--- |
| 1 | `pm-acv-detox-gummies-1.png` | `ACV Detox Gummies bottle` |
| 2 | `pm-acv-detox-gummies-2.jpg` | `ACV Detox Gummies on a limestone counter` |
| 3 | `pm-acv-detox-gummies-3.jpg` | `ACV Detox Gummies daily routine` |
| 4 | `pm-acv-detox-gummies-4.jpg` | `ACV Detox Gummies label` |

### 2.5 WordPress Homepage Row Entry (`spa_shop_products()` in `inc/render.php`)

```php
array( 'handle' => 'acv-detox-gummies', 'goal' => 'Dietary supplement', 'name' => 'ACV Detox Gummies', 'price' => '$49' ),
```

### 2.6 Flags for Dan (ACV Detox Gummies)

1. **Folate %DV anomaly on supplier label (`70%` vs. `100%`):** `ROC930-label.png` prints `Folate (240 mcg Folic Acid) | 400mcg DFE | 70%`, even though 400 mcg DFE is 100% of the FDA Daily Value. Transcribed verbatim as `70%` from the supplier label (`[CONFIRM: 70% vs. 100% DV on final printed label]`).
2. **Serving Size wording (`2 Pieces` vs. `2 Gummies`):** `ROC930-label.png` prints `Serving Size: 2 Pieces` in Supplement Facts, while Suggested Use prints `two (2) Gummies` and Dan's approved front bottle artwork prints `PER 2-GUMMY SERVING`. Transcribed `2 Pieces` verbatim in `serving` and `2 gummies` in `use`, `basis`, and `steps`.
3. **Supplier label spelling quirks (transcribed verbatim):** `ROC930-label.png` prints `Included Added Sugars`, `as sodium Citrate`, `Natural Apple Flavour` (British spelling, vs. `NATURAL APPLE FLAVOR` on Dan's bottle front), and `B-Carotene`. Confirm whether to keep verbatim or normalize spelling to match the final printed bottle.
4. **Supplier front-panel claims stripped:** `ROC930-label.png` lists three front-panel claims (digestive health, natural detoxification, weight loss). All three are omitted from the listing copy for Google Ads compliance.
5. **No Net Weight on label:** Neither `ROC930-label.png` nor the approved front bottle render lists a Net Weight in grams or ounces, so `count` and `basis` use gummy count and servings only (`60 gummies · 30 servings`), matching the other capsule and tablet products.
6. **Pack prices (confirmed by Dan, 2026-12-10):** 1 bottle `$49.00`, 3 bottles `$135.00`, 6 bottles `$244.00`.
