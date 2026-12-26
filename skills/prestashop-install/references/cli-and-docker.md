# Install from the command line, or try locally with Docker

Checked against PrestaShop 9 developer docs (read December 2026):
- CLI installer: https://devdocs.prestashop-project.org/9/basics/installation/advanced/install-from-cli/
- Docker: https://devdocs.prestashop-project.org/9/basics/installation/environments/docker/

Check the current version of each page before you use it.

## Command-line installer (`index_cli.php`)

Run it from the `install` folder of the shop (the docs also name `install-dev` for development copies). Without arguments it lists every option.

Options named in the docs, with their defaults:

| Option | Default | What it does |
| --- | --- | --- |
| `--domain` | localhost | Shop domain, without http or https |
| `--ssl` | 0 | 1 turns SSL on |
| `--base_uri` | / | Path after the domain |
| `--db_server` | localhost | Database host. A port can follow, for example `host:3307` |
| `--db_name` | prestashop | Database name. Change it |
| `--db_user` | root | Database user. Do not use root on a live shop |
| `--db_password` | empty | Database password |
| `--db_clear` | **1** | Drops existing tables. Pass 0 |
| `--db_create` | 0 | 1 creates the database if it does not exist |
| `--prefix` | ps_ | Table prefix. Change it |
| `--engine` | InnoDB | Database engine |
| `--name` | PrestaShop | Shop name |
| `--country` | fr | Two-letter country code |
| `--language` | en | Two-letter language code |
| `--timezone` | Europe/Paris | Time zone name |
| `--firstname`, `--lastname` | John, Doe | Owner's name |
| `--email` | public sample address | Owner's login email. Always pass it |
| `--password` | public sample password | Owner's back office password. Always pass it |
| `--rewrite` | 1 | Rewrite engine on |
| `--fixtures` | 1 | 0 means no demo products (the docs call this "demo products") |
| `--theme` | hummingbird (9.1 and later) | Theme name |
| `--newsletter` | on | 0 skips the newsletter sign-up. Not in the docs' list; accepted by 9.2.2 |
| `--modules` | all | Comma-separated module list |
| `--step` | all | all, database, fixtures, theme, modules or postInstall |
| `--license` | 0 | Show the license after install |

The command to copy, with a safe way to type the passwords, is in section 2c of the skill.

- Passwords on the command line can be seen by other users on the machine while the command runs.
- `--country` also decides which taxes, currency and extra language come with the shop.

## Docker, for a private copy on your own computer

Install Docker Desktop, make an empty folder, and save this in it as `docker-compose.yml`. Replace both passwords with your own.

```yaml
services:
  db:
    image: mariadb:11.4
    environment:
      MARIADB_DATABASE: prestashop
      MARIADB_USER: prestashop
      MARIADB_PASSWORD: change-this-1
      MARIADB_ROOT_PASSWORD: change-this-2
    volumes:
      - db:/var/lib/mysql
  shop:
    image: prestashop/prestashop:9.2.2-apache
    depends_on:
      - db
    ports:
      - "127.0.0.1:8080:80"
    volumes:
      - shop:/var/www/html
volumes:
  db:
  shop:
```

1. Run `docker compose up -d` in that folder and wait a minute or two.
2. Open http://localhost:8080 and follow the installer. Database server `db`, name and user `prestashop`, and your first password.
3. If the back office asks you to delete the `install` folder: `docker compose exec shop rm -rf /var/www/html/install`. If it asks you to rename `admin`: `docker compose exec shop mv /var/www/html/admin /var/www/html/admin-x7k2`, with your own ending.

- `127.0.0.1` keeps the shop on this computer. Nobody else can see it, and sku42 cannot reach it.
- Look up the newest version tag at https://hub.docker.com/r/prestashop/prestashop before you start.
- `docker compose down -v` deletes the copy with everything in it.

## Hosting requirements check (optional)

PrestaShop's docs describe a tool, `phppsinfo.php`, that you upload to the shop folder to check the server. Open it in the browser, then delete the file. Details are at https://devdocs.prestashop-project.org/9/basics/installation/system-requirements/
