---
name: prestashop-setup
description: Set up a new PrestaShop shop before it opens - company details, languages, currency, taxes, delivery, payment, emails, legal pages, privacy - and place a test order. Use after installing, or when someone asks what is still missing before opening the shop.
---

# Set up the shop

Go through the list with the person, one block at a time. Record what is done in the shop notes. If they ask whether an existing shop is ready to open, go through this list and ask about each part. Menu names are from PrestaShop 9.2 in English.

Docs used here: PrestaShop 9 developer docs, https://devdocs.prestashop-project.org/9/ . The docs describe the software. They do not give tax, legal or payment rules, so those points are for the person to check with the right source.

## 1. Clear away the samples

A new shop shows sample content that buyers would see. Change or switch off each:

| Sample | Where |
| --- | --- |
| Logo "my store", browser icon | **Design > Theme & Logo** |
| Slides, "Custom Text Block", the 20% banner | **Modules > Module Manager**: Image slider, Custom text block, Banner |
| "edit with the Customer Reassurance module" on products | Module **Customer Reassurance** |
| Sample products, categories, brands | **Catalog** |
| Sample text in Delivery, Legal Notice, Terms, About us, Secure payment | **Design > Pages** |
| Carriers "My carrier", "Click and collect" | **Shipping > Carriers** |

## 2. Company and region

- **Shop Parameters > Contact > Stores**: legal name, address, registration number, phone, email. Buyers must be able to see who sells.
- **International > Localization**: default language, country, currency, time zone, units. Set the currency before the first product.
- **International > Localization > Languages**: add only languages they will really translate. A half-translated shop looks broken. Read a category page in each language after adding it.
- **International > Localization**: set **Set default country from browser language** to **No**. A new shop has it on, so PrestaShop guesses the visitor's country, and visitors with an American browser see prices without VAT.
- **International > Locations > Countries**: switch off every country they do not sell to. A new shop has a few on that you may not need, such as France and the United States.

## 3. Taxes

Ask: are you registered for VAT? Do you sell to buyers in other countries? Then:

- **Not registered:** prices without added VAT. In **International > Taxes** switch tax off, or use rule 0 on products. The person asks their accountant what the invoice must say.
- **Registered:** check the rates that came with the country under **International > Taxes > Tax Rules**. Packs can be out of date. The person confirms each rate with their tax office or accountant.
- **Selling to consumers in other EU countries:** the buyer's country's VAT applies once such sales pass a yearly threshold (€10,000 for the whole EU at the last check). Name the One Stop Shop (OSS) scheme and send them to the accountant.

The docs have a console command, `prestashop:taxes:update-eu-tax-rule-groups`, to update EU tax rule groups (https://devdocs.prestashop-project.org/9/development/components/console/prestashop-taxes-update-eu-tax-rule-groups/). It takes no arguments. It is a developer tool; ask the person's developer before running it on a live shop.

## 4. Delivery

**Shipping > Carriers > Add new carrier**, one per real service. For each: name buyers recognise, delivery time in words, zones, price by weight or by order total, largest size and weight. Product weights must be filled in when price goes by weight.

If the delivery company has a PrestaShop module, prefer it for labels and pick-up points. Check that it names 9.2, and test it with the checkout the shop uses (one-page or four-page).

## 5. Payment

- Card payment comes through a payment provider's module. Compare two or three that serve the person's country, from the providers' own pages: fees, payout time, local methods their buyers use. Give links and the date.
- Install the module only from the PrestaShop Marketplace or the provider itself. The person enters the keys; they never go in the chat.
- The built-in bank transfer (Wire payment), cheque and cash on delivery modules need their details filled in, or must be switched off.
- **Payment > Preferences** decides which countries, currencies and groups see each method. A missing method at checkout is usually here.

## 6. Email

By default the server sends email itself, and much of that lands in spam. To send through a mail provider, set its SMTP details in **Advanced Parameters > E-mail** (the page has a test email box). The person types the password there. Ask the mail provider for the SPF, DKIM and DMARC records and add them at the domain. Press **Send a test email** and check the inbox and the spam folder.

Mail page: https://devdocs.prestashop-project.org/9/development/mail/

## 7. Legal pages and privacy

Do not write final legal text. Make a draft or an outline if asked, mark it as a draft, and have it checked for their country. A chamber of commerce or trade association often has templates.

For a shop selling to consumers in the EU, raise each point and let the person confirm it with a lawyer or official source:

- Legal notice, terms, delivery, payment, privacy and returns pages, linked in the footer.
- **Online withdrawal function.** Reported as required since 19 June 2026 (Directive (EU) 2023/2673): buyers must be able to withdraw from the contract online, in two steps, and get a confirmation. **PrestaShop 9.2.2 has no such function**; it is proposed for 9.3 (https://github.com/PrestaShop/PrestaShop/pull/43548). Until then it takes a module. Check the current state first.
- Product safety details on each product: manufacturer name, postal and electronic address, warnings in the buyer's language (GPSR).
- "Was" prices: the lowest price of the last 30 days.
- Cookie choice: nothing beyond the necessary cookies before the visitor agrees. The built-in **Official GDPR compliance** module handles consent boxes and data requests; it is not a cookie banner.
- Remove any link to the EU online dispute (ODR) platform. It closed in July 2025.
- Accessibility rules, and whether a small company is exempt.

Set the terms page in **Shop Parameters > Order Settings**, so buyers must accept it.

## 8. Orders and stock

- **Shop Parameters > Product Settings**: do not allow orders for products out of stock, unless they make to order.
- **Shop Parameters > Order Settings**: guest checkout on. Most first-time buyers do not want an account.
- **Design > Checkout**: choose one-page or four-page checkout. The page offers One-page checkout (marked Recommended) and Four-page checkout; a new 9.2 shop starts with four pages. After changing it, test payment and delivery modules again: the docs say they must work with both ([9.2 changes](https://devdocs.prestashop-project.org/9/modules/core-updates/9.2/)).

## 9. Test order

Before opening, with maintenance mode on and the person's IP allowed:

1. Order as a guest on a phone, to an address in each country they sell to, with each payment method. Use the provider's test mode, then one real small payment.
2. Check: price, tax, delivery price, confirmation page, email to the buyer, email to the shop, invoice.
3. Change the order to shipped and cancel another. Check stock goes back and the emails are right.
4. Refund the real payment.

Then open the shop: set **Enable store** back to Yes in **Shop Parameters > General**, **Maintenance** tab.
