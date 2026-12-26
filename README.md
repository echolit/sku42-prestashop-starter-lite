# sku42 PrestaShop Starter Lite

Skills for Claude that help a seller open a first PrestaShop 9 shop: choose hosting and install, set up the shop before it opens, and import products from a spreadsheet.

| Skill | Helps with |
| --- | --- |
| prestashop-start | Where you are and what comes next |
| prestashop-install | Choosing hosting, installing, making the shop safe |
| prestashop-setup | Company details, taxes, delivery, payment, emails, legal pages, test order |
| prestashop-products | Product codes, texts, and turning a spreadsheet into files PrestaShop accepts |

**Install:** in Claude, open Customize, then Plugins, then add the plugin. Then say: "Help me open a PrestaShop shop."

**What it runs, sends and fetches:** the only program is `prestashop-products/scripts/make_import.py`. It runs where Claude runs its commands, uses only the Python standard library, and reads and writes CSV files in the folder you give it. It sends nothing and fetches nothing. The hosting list has links that open in your browser only when you click them. The plugin has no connection to sku42 or any other service, and it never asks you to put passwords or keys in the chat.

**Notes:** checked with PrestaShop 9.2.2. Prices of hosts and payment providers are not listed because they change; compare them on each provider's own page. Tax and legal points are for you to confirm with your accountant or a lawyer.

This plugin is made by sku42, not by PrestaShop. PrestaShop is a trademark of its owner.
