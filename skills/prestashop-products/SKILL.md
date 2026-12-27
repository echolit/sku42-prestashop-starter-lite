---
name: prestashop-products
description: Get products into PrestaShop - plan categories and codes, write product texts, check a spreadsheet and turn it into files PrestaShop's importer accepts, including sizes and colours. Use for adding products, bulk import from Excel or CSV, supplier price lists, or cleaning up product data.
---

# Products

Docs used here: import component https://devdocs.prestashop-project.org/9/development/components/import/ and stock FAQ https://devdocs.prestashop-project.org/9/faq/stock/ . Labels on the import screen can differ by version, so check each one on the person's shop.

## Codes first

Every product, and every size or colour, needs its own code in PrestaShop's **Reference** field. It is what the importer uses to update instead of making a second copy, and what sku42 uses to match: **the reference must equal the SKU code in sku42**. So: unique, short, no spaces, never reused, never changed later. If they already have codes on a marketplace or on boxes, keep those.

## A few products

Add up to about ten by hand: **Catalog > Products > Add new product**. Fill in name, reference, category, price without tax, tax rule, quantity, weight, pictures, summary, description, and the safety details of the maker.

## Many products: spreadsheet

Write the import files by hand from the templates in `references/`. Do not run any program for this. The first line of each template is the column order that PrestaShop's importer expects, separated by semicolons:

- `references/products-import-header.csv`: products, one row per product, using the same column order.
- `references/variants-import-header.csv`: sizes and colours (combinations), only if there are variants.

1. Get the list. Ask for the file they have; do not make them retype it.
2. Map their columns to the template columns. Show the mapping and the first three rows before going on. Never guess a missing price, barcode or tax rule: leave it out and list it.
3. Prices are **without tax**. If the list has prices with tax, ask for the rate and calculate, and show one example.
4. The tax rule number is the ID shown in **International > Taxes > Tax Rules**.
5. Check the file yourself before the person imports it: every product has a unique reference, a name, a category, a price and a tax rule ID; the separator is `;` everywhere; no row is cut short; any text with a `;` is in quotes. Fix with the person, not for them.
6. Save the files as `prestashop-products.csv`, and `prestashop-variants.csv` if there are variants.

### Import it

Make a backup first. **Import three products, look at them in the shop, then import the rest.**

1. **Advanced Parameters > Import**. What to import: **Products**. Choose `prestashop-products.csv`, and the language of the file.
2. Field separator `;` and multiple value separator `,`. Both are the defaults.
3. **Use product reference as key: Yes.** It is shown when the type is Products (hidden for Categories). Otherwise the next import makes copies.
4. **Delete all … before import: No.** The docs' default for this option is off, so keep it off. Force all ID numbers: **No** (the docs' default is also off).
5. **Next step**. The columns are already matched in the right order. In step 2 you can set the number of rows to skip at the top of the file; use 1 for the header row. Look at the preview, then **Import**.
6. If there is `prestashop-variants.csv`, repeat with **Combinations**, also with the reference as key. Always import both files, one right after the other: importing products again sets the stock of products with sizes to 0 until the second file is in.
7. **Update the search index.** Products imported this way are not searchable until the index is updated. Go to **Configure > Shop Parameters > Search**, section **Indexing**, and click **Add missing products to the index**. Then search the shop for one of the new products. If it does not show, click the button again and check once more.

Set **Send notification email** to No, or the import may complain that an email could not be sent.

### Good to know

- The file holds one language. In a shop with more languages, the other ones get the same text until it is translated. Import again per language, choosing it in step 1, or translate on the product page.
- The **first** category is the main one. `Kitchen/Cups` makes Cups inside Kitchen. Missing categories are created, so spell them the same every time.
- Pictures are fetched by the shop's server from public addresses. `localhost` and private network addresses are refused.
- **Importing again overwrites quantities.** Once sku42 sends stock to the shop, change stock in sku42 only, and do not import stock here.
- **Stock in PrestaShop:** a product has three stock numbers in the database: `quantity` (what buyers can still order), `physical_quantity` (what is on the shelf) and `reserved_quantity` (held for unpaid or unshipped orders). The docs advise changing stock through **Catalog > Stock**, which records each change as a stock movement, rather than typing into the product page. See the stock FAQ above.

## Product texts

Write from facts the person gives: material, size, what is in the box, who it is for, care. Ask for what is missing. Do not invent features, certificates or reviews, and do not copy a supplier's or competitor's text. Give:

- **Name**: what it is, the thing that sets it apart, size or colour. Under 70 characters.
- **Summary**: one or two sentences that answer "is this for me?".
- **Description**: short paragraphs, then a list of facts.
- **Meta title and meta description**: up to about 60 and 155 characters.

Pictures: same background and shape for all, at least 1200 pixels on the long side, under 500 KB each, with a short description. These sizes are a suggestion, not a PrestaShop rule.
