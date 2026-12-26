---
name: prestashop-install
description: Choose hosting and install PrestaShop 9, through a hosting panel or the command line, and make the new shop safe. Use when someone wants to install PrestaShop, asks which hosting to take, or an installation fails.
---

# Install PrestaShop

Official pages used here (PrestaShop 9 developer docs, read December 2026):
- System requirements: https://devdocs.prestashop-project.org/9/basics/installation/system-requirements/
- Command-line install: https://devdocs.prestashop-project.org/9/basics/installation/advanced/install-from-cli/
- 9.2 changes for modules and themes: https://devdocs.prestashop-project.org/9/modules/core-updates/9.2/
- Docs home: https://devdocs.prestashop-project.org/9/

## 1. Choose where the shop runs

**No hosting yet? Offer a host with one-click PrestaShop.** Its panel installs the shop, so there is nothing to upload and no database to make by hand. **Read [references/hosts.md](references/hosts.md) first**: it lists hosts by country, with links to their own PrestaShop pages and what those pages say. Show the ones for the person's country, with links, and let the person choose. If you do not know the country, ask. If no local host is listed, say so and show the international pages.

PrestaShop and sku42 work with any host that meets the requirements below; if they already have one that does, stay there.

Do not add hosts from memory, and do not call one "best" or "safest": we have not tested them and sku42 does not rank them.

**Never state a price, not even a rough or a remembered one.** Prices change. Send the person to the host's page, and tell them what to compare there: the price after the first term, how many years they pay at once, tax, SSL, backups and email, and the refund period.

**Ask the host before paying:** which PrestaShop version does the installer give today? Is 512 MB of PHP memory possible on this plan?

Other ways to run a shop:

| Way | Good when | Watch out |
| --- | --- | --- |
| **PrestaShop Hosted** | They want nobody's server to look after | Monthly fee. Before paying, ask whether own themes, own modules and the Webservice are allowed: a custom design and a connection to sku42 need them |
| **Shared hosting with a panel** (the hosts in the list, or others with cPanel or Plesk) | First shop, small budget | Must meet the list below. "One-click" installers may give an old version |
| **Own server or container** | They or a helper know Linux | They do updates, backups and security themselves |

**What the hosting must have for 9.2** (from PrestaShop's system requirements page; check the current page first)

- PHP 8.1 to 8.5; the docs recommend 8.5. The 9.2.2 installer refuses anything else.
- MySQL 5.7 or newer, or MariaDB 10.2 or newer. One empty database.
- PHP memory limit (`memory_limit`) of 512 MB, which the docs give as the minimum recommended value.
- PHP extensions: curl, dom, fileinfo, gd, iconv, intl, json, mbstring, openssl, pdo, pdo_mysql, simplexml, zip. `allow_url_fopen` on.
- Apache 2.4 or later with URL rewriting (`mod_rewrite`, `AllowOverride All`), or nginx 1.0 or later with PrestaShop's rules.
- A free https certificate, daily backups, and a way to run a scheduled task.
- The server may open connections to the internet. The installer downloads language packs and stops with "Cannot download language pack" when it cannot.

No hosting yet and they only want to try? Suggest a local copy with Docker, and say that nobody else can see it and sku42 cannot reach it. Steps are in [references/cli-and-docker.md](references/cli-and-docker.md).

## 2a. Install with the host's one-click installer

Screens differ from host to host. Look up the host's own help page for PrestaShop and follow it. Hostinger's is https://support.hostinger.com/en/articles/6949182-how-to-install-prestashop-using-auto-installer

1. Connect the domain and make sure `https://` works for it.
2. Find the installer in the panel. Common names: Auto Installer, App Installer, Installatron, Softaculous, 1-click modules. Search for PrestaShop.
3. **Choose the newest version: 9.2.2 or later.** Earlier 9 versions have a critical security hole. If only an older one is offered, use 2b in the same hosting, or ask the host.
4. Shop title, an email that works, a user name and a long password. The person types them; they do not go in the chat. Leave the installation folder empty, so the shop opens at the domain itself. Choose a new database.
5. Automatic updates: small versions only, or off, with a backup before each update.
6. Install. Save the back office address it shows.
7. "Too many redirects": in PrestaShop open **Shop Parameters > General** and switch on SSL.

Then go to section 3. Installers may add demo products and may not rename the admin folder, so check both.

## 2b. Install by hand through any hosting panel

1. Point the domain to the hosting. Switch on the https certificate and wait until `https://` opens without a warning.
2. Create a database and a database user with its own long password. The person writes them down; they do not go in the chat.
3. Download PrestaShop from https://prestashop.com/versions/. Upload the ZIP to the web folder of the domain and unpack it there. If unpacking gives another ZIP and an `index.php`, that is right: leave them.
4. Open the domain. The assistant starts. Choose language, country, shop name, an email that works, and a long password.
5. Choose **no demo products** if the shop will open soon. They help only for trying out the design.
6. Enter the database details, press test, continue.

## 2c. Install from the command line

The download holds a second file, `prestashop.zip`: unpack that one into the web folder. Then run this in the shop's `install` folder, as the user the web server runs as. Ask the person to type the passwords themselves; do not take them in chat.

```bash
read -rsp 'Database password: ' DBP; echo; read -rsp 'New back office password: ' ADP; echo
php -d memory_limit=1G index_cli.php \
  --domain=www.example.com --ssl=1 \
  --db_server=127.0.0.1 --db_name=shop --db_user=shop --db_password="$DBP" --db_clear=0 \
  --name="Shop name" --language=en --country=lt --timezone=Europe/Vilnius \
  --firstname=First --lastname=Last --email=owner@example.com --password="$ADP" \
  --fixtures=0 --newsletter=0
unset DBP ADP
```

- **`--db_clear` is 1 by default and deletes existing tables.** Always pass `--db_clear=0`, and use an empty database.
- **Always pass `--password` and `--email`.** The defaults are public.
- `php index_cli.php` alone lists every option; [references/cli-and-docker.md](references/cli-and-docker.md) explains them.
- On a shared machine other users can see command arguments while it runs. Use the browser way there.

It ends with "-- Installation successful! --". Give the back office address to the person only, not to the notes.

## 3. Make it safe, before anything else

- [ ] PrestaShop 9.2 removes the `install` folder by itself after a successful install. Check that it is gone. If it is still there, delete it.
- [ ] The admin folder is renamed to `admin` plus a random suffix. Write the new name down with the back office address.
- [ ] The person saves the back office address and password in a password manager.
- [ ] `http://` leads to `https://`.
- [ ] Debug mode is off: **Advanced Parameters > Performance > Debug mode**. It slows the shop and can show internal details to visitors, so switch it off after use.
- [ ] Version is the newest of its line: **Advanced Parameters > Information**.
- [ ] Backups run daily, include files and database, are stored outside the server, and one was restored as a test. Steps: https://devdocs.prestashop-project.org/9/basics/keeping-up-to-date/backup/ (the docs say never leave backups in a publicly reachable folder).
- [ ] While building, maintenance mode is on: **Shop Parameters > General**, **Maintenance** tab. Its switch is **Enable store**: set it to No while building, and add the person's own IP address there. Set it back to Yes to open the shop.

Next: `prestashop-setup`.

## When it fails

| What they see | Likely cause |
| --- | --- |
| Blank page or "500" | Read the PHP error log in the panel. Often memory under 512 MB or a missing extension |
| "Cannot download language pack" | The server cannot reach the internet. The host must allow it |
| Home works, every other page is "404" | URL rewriting is off. Ask the host for `mod_rewrite` and `AllowOverride All`, then save **Shop Parameters > Traffic & SEO** again |
| "PrestaShop requires a PHP version between" | Change the PHP version in the panel, also for the command line |
| Endless redirect, or the back office login does not open | https ends at a proxy or CDN in front, so PrestaShop thinks the visit is http. Set the CDN to full https. On an own server with Apache behind a proxy that always sets the header itself, add `SetEnvIf X-Forwarded-Proto "^https$" HTTPS=on` |
