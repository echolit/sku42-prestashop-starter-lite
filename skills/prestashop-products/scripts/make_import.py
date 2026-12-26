#!/usr/bin/env python3
"""Check a simple product list and turn it into files PrestaShop's own importer accepts.

  make_import.py template                      print the column names to fill in
  make_import.py build products.csv --out DIR  check, then write the import files

Writes prestashop-products.csv, and prestashop-variants.csv when the list has variants.
Columns are in the order PrestaShop 9.2 pre-selects, so nothing has to be matched by hand.
Nothing is written while the list has errors. Only the standard library is used.
"""
import argparse, csv, io, os, re, sys
from decimal import Decimal, InvalidOperation

COLS = {
    "code": "your own SKU code, unique. The same code goes into sku42",
    "variant_of": "only for a variant: the code of its product",
    "options": "only for a variant: Size=M|Colour=Red",
    "name": "product name",
    "category": "categories separated by | . The first is the main one. Parent/Child makes a subcategory",
    "price_without_tax": "for a variant: its full price without tax, or empty for the product's price",
    "tax_rule_id": "number from International > Taxes > Tax Rules",
    "quantity": "whole number. Leave it on the variants, not on their product",
    "cost": "optional", "brand": "optional", "barcode": "optional EAN-13", "weight_kg": "optional",
    "summary": "optional", "description": "optional", "meta_title": "optional", "meta_description": "optional",
    "image_urls": "optional, separated by | , https addresses",
    "image_texts": "optional, separated by | , one description per image",
    "condition": "optional: new, used or refurbished", "active": "1 = visible, 0 = hidden",
}
NEED = ["code", "name", "category", "price_without_tax", "tax_rule_id", "quantity"]
PRODUCT = ["Product ID", "Active (0/1)", "Name *", "Categories (x,y,z...)", "Price tax excluded", "Tax rules ID",
           "Wholesale price", "On sale (0/1)", "Discount amount", "Discount percent", "Discount from", "Discount to",
           "Reference #", "Supplier reference #", "Supplier", "Manufacturer", "EAN13", "ISBN", "UPC", "MPN", "Ecotax",
           "Width", "Height", "Depth", "Weight", "Delivery in stock", "Delivery out of stock", "Quantity",
           "Minimal quantity", "Low stock level", "Low stock alert", "Stock location", "Visibility",
           "Additional shipping cost", "Unity", "Unit price", "Summary", "Description", "Tags", "Meta title",
           "Meta description", "URL rewritten", "Text when in stock", "Text when backorder allowed",
           "Available for order", "Product available date", "Product creation date", "Show price", "Image URLs",
           "Image alt texts", "Delete existing images", "Feature", "Available online only", "Condition"]
VARIANT = ["Product ID*", "Product Reference", "Attribute (Name:Type:Position)*", "Value (Value:Position)*",
           "Supplier reference", "Reference", "EAN13", "ISBN", "UPC", "MPN", "Wholesale price", "Impact on price",
           "Ecotax", "Quantity", "Minimal quantity", "Low stock level", "Low stock alert", "Stock location",
           "Impact on weight", "Default (0 = No, 1 = Yes)"]


def number(s):
    s = s.strip().replace("\u00a0", "").replace(" ", "")
    if "," in s and "." in s:
        raise InvalidOperation
    n = Decimal(s.replace(",", "."))
    if not n.is_finite():
        raise InvalidOperation
    return n


def ean_ok(s):
    return bool(re.fullmatch(r"\d{13}", s)) and (10 - sum(int(d) * (3 if i % 2 else 1) for i, d in enumerate(s[:12])) % 10) % 10 == int(s[12])


def read(path):
    raw = open(path, "rb").read()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        sys.exit("STOPPED: the file is not UTF-8. In Excel choose 'CSV UTF-8 (Comma delimited)' when saving.")
    head = text.split("\n", 1)[0]
    sep = max(";,\t", key=head.count)
    r = csv.DictReader(io.StringIO(text, newline=""), delimiter=sep)
    r.fieldnames = [(h or "").strip().lower() for h in (r.fieldnames or [])]
    miss = [c for c in NEED if c not in r.fieldnames]
    if miss:
        sys.exit("STOPPED: missing columns: " + ", ".join(miss) + ". Run 'template' to see them all.")
    extra = [c for c in r.fieldnames if c not in COLS]
    rows = []
    for x in r:
        if None in x or None in x.values():
            sys.exit("STOPPED: line %d has more or fewer cells than the header." % r.line_num)
        y = {c: (x.get(c) or "").strip() for c in COLS}
        if any(y.values()):
            rows.append((r.line_num, y))
    return rows, extra


def check(rows):
    err, warn = [], []
    codes = {}
    for n, r in rows:
        k = r["code"]
        if not k:
            err.append((n, "no code"))
        elif k.lower() in codes:
            err.append((n, "code '%s' is already on line %d" % (k, codes[k.lower()])))
        else:
            codes[k.lower()] = n
        if len(k) > 64 or re.search(r"[<>;={}]", k):
            err.append((n, "code '%s' is over 64 characters or has one of < > ; = { }" % k))
    parents = {r["code"]: (n, r) for n, r in rows if not r["variant_of"]}
    seen = {}
    for n, r in rows:
        bad = lambda m: err.append((n, "%s: %s" % (r["code"] or "?", m)))
        var = bool(r["variant_of"])
        if var:
            if r["variant_of"] not in parents:
                bad("variant_of '%s' is not the code of a product in this file" % r["variant_of"])
            opts = [o.split("=") for o in r["options"].split("|")] if r["options"] else []
            if not opts or any(len(o) != 2 or not o[0].strip() or not o[1].strip() for o in opts):
                bad("options must look like Size=M|Colour=Red")
            elif re.search(r"[:,]", r["options"]):
                bad("options may not contain : or ,")
            else:
                names = tuple(sorted(o[0].strip() for o in opts))
                first = seen.setdefault(r["variant_of"], (names, set()))
                vals = tuple(sorted((a.strip(), b.strip()) for a, b in opts))
                if names != first[0]:
                    bad("uses other option names than the product's first variant")
                if vals in first[1]:
                    bad("same options as another variant of this product")
                first[1].add(vals)
        else:
            if r["options"]:
                bad("has options but no variant_of")
            if not r["name"]:
                bad("no name")
            elif len(r["name"]) > 128 or re.search(r"[<>;=#{}]", r["name"]):
                bad("name is over 128 characters or has one of < > ; = # { }")
            if not r["category"]:
                bad("no category")
            if "," in r["category"]:
                bad("category names may not contain a comma")
            if not r["tax_rule_id"].isdigit():
                bad("tax_rule_id must be a number. 0 means no tax")
            if not r["image_urls"]:
                warn.append((n, r["code"] + ": no image"))
            if not r["description"] and not r["summary"]:
                warn.append((n, r["code"] + ": no description"))
        for c in ("price_without_tax", "cost", "weight_kg"):
            if r[c] or (c == "price_without_tax" and not var):
                try:
                    v = number(r[c])
                    if v < 0 or (c == "price_without_tax" and v == 0):
                        bad(c + " must be above zero" if c == "price_without_tax" else c + " is negative")
                except InvalidOperation:
                    bad("%s '%s' is not a plain number like 12.50" % (c, r[c]))
        if r["quantity"] and not re.fullmatch(r"\d+", r["quantity"]):
            bad("quantity '%s' is not a whole number" % r["quantity"])
        elif not r["quantity"] and (var or r["code"] not in {x["variant_of"] for _, x in rows}):
            bad("no quantity. Write 0 if there is none")
        if r["barcode"] and not ean_ok(r["barcode"]):
            bad("barcode '%s' is not a valid EAN-13. Excel may have changed it" % r["barcode"])
        if r["condition"] not in ("", "new", "used", "refurbished"):
            bad("condition must be new, used or refurbished")
        if r["active"] not in ("", "0", "1"):
            bad("active must be 0 or 1")
        for u in filter(None, r["image_urls"].split("|")):
            if not re.fullmatch(r"https?://[^\s,|]+", u.strip()):
                bad("image address '%s' must start with https:// and have no spaces or commas" % u)
        if var and r["image_urls"]:
            warn.append((n, r["code"] + ": images on a variant are not imported. Put them on the product"))
    return err, warn


def write(path, header, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";", lineterminator="\n")
        w.writerow(header)
        w.writerows([[r.get(h, "") for h in header] for r in rows])
    print("WROTE %s (%d rows)" % (path, len(rows)))


def build(a):
    rows, extra = read(a.file)
    err, warn = check(rows)
    if extra:
        print("Ignored columns: " + ", ".join(e or "(no name)" for e in extra))
    for n, m in warn[:20]:
        print("NOTE line %d  %s" % (n, m))
    if len(warn) > 20:
        print("NOTE and %d more notes" % (len(warn) - 20))
    if err or not rows:
        for n, m in err[:50]:
            print("ERROR line %d  %s" % (n, m))
        sys.exit("STOPPED: %d errors, nothing written." % len(err) if err else "STOPPED: no products in the file.")
    lst = lambda s: ",".join(x.strip() for x in s.split("|") if x.strip())
    num = lambda s: format(number(s), "f") if s else ""
    prod, var, first = [], [], set()
    by = {r["code"]: r for _, r in rows if not r["variant_of"]}
    for _, r in rows:
        if not r["variant_of"]:
            texts = lst(r["image_texts"].replace(",", " ")) or ",".join(
                [r["name"].replace(",", " ")] * len([u for u in r["image_urls"].split("|") if u.strip()]))
            prod.append({"Active (0/1)": r["active"] or "1", "Name *": r["name"], "Categories (x,y,z...)": lst(r["category"]),
                "Price tax excluded": num(r["price_without_tax"]), "Tax rules ID": r["tax_rule_id"], "Wholesale price": num(r["cost"]),
                "Reference #": r["code"], "Manufacturer": r["brand"], "EAN13": r["barcode"], "Weight": num(r["weight_kg"]),
                "Quantity": r["quantity"] or "0", "Minimal quantity": "1", "Visibility": "both", "Summary": r["summary"],
                "Description": r["description"], "Meta title": r["meta_title"], "Meta description": r["meta_description"],
                "Available for order": "1", "Show price": "1", "Image URLs": lst(r["image_urls"]), "Image alt texts": texts,
                "Delete existing images": "1" if r["image_urls"] else "0", "Condition": r["condition"] or "new"})
        else:
            p = by[r["variant_of"]]
            opts = sorted([x.strip() for x in o.split("=")] for o in r["options"].split("|"))
            diff = lambda c: format(number(r[c]) - number(p[c] or "0"), "f") if r[c] else "0"
            var.append({"Product Reference": p["code"], "Reference": r["code"], "EAN13": r["barcode"],
                "Attribute (Name:Type:Position)*": ",".join("%s:select:%d" % (o[0], i) for i, o in enumerate(opts)),
                "Value (Value:Position)*": ",".join("%s:%d" % (o[1], i) for i, o in enumerate(opts)),
                "Wholesale price": num(r["cost"]), "Impact on price": diff("price_without_tax"), "Quantity": r["quantity"],
                "Minimal quantity": "1", "Impact on weight": diff("weight_kg"),
                "Default (0 = No, 1 = Yes)": "0" if p["code"] in first else "1"})
            first.add(p["code"])
    os.makedirs(a.out, exist_ok=True)
    write(os.path.join(a.out, "prestashop-products.csv"), PRODUCT, prod)
    if var:
        write(os.path.join(a.out, "prestashop-variants.csv"), VARIANT, var)


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(dest="cmd", required=True)
sub.add_parser("template")
x = sub.add_parser("build"); x.add_argument("file"); x.add_argument("--out", default=".")
a = ap.parse_args()
if a.cmd == "template":
    print(",".join(COLS))
    for k, v in COLS.items():
        print("  %-18s %s" % (k, v))
else:
    build(a)
