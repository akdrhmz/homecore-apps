# HomeCore Apps

**Docker Compose templates for 27 applications** used by the HomeCore store, plus a single-file catalog (`index.json`).
Each application lives in its own folder with a runnable `compose.yaml`: `git clone` and `docker compose up -d` is all it takes.
HomeCore reads `index.json` for the name, description, category, icon and default port to render store cards.

- **Plain Docker Compose:** no custom syntax; every folder is a standalone stack.
- **Single source:** description, port and icon metadata live only in `index.json`, never duplicated inside compose files.
- **Bilingual:** every app has Turkish and English tagline + description.
- **Validated:** CI checks all 27 stacks on every push and PR (schema, YAML, image rules).
- **Current:** images mostly track `latest`/`stable` channels; version-pinned images are checked weekly by Dependabot.

## Quick start

```bash
git clone https://github.com/akdrhmz/homecore-apps.git
cd homecore-apps/apps/jellyfin
docker compose up -d
```

Open `http://localhost:8096`. Stop with `docker compose down`; remove with data via `docker compose down -v`.
Pull newer images with `docker compose pull && docker compose up -d`.

## Ports, data and environment variables

- Every web UI port uses `${PORT:-<default>}` inside compose; override with `PORT=8196 docker compose up -d`.
- Default ports are listed in `index.json` → `apps[].default_port` (and in the table below).
- Persistent data lives in named volumes; stacks are independent of each other.
- Immich database password comes from `DB_PASSWORD` (a sample default is shipped; change it).
- Never commit your own `.env` file (it is in `.gitignore`).

## Application list

| Application | id | Category | Default port |
|---|---|---|---|
| AdGuard Home | `adguardhome` | network | 3000 |
| Jellyfin | `jellyfin` | media | 8096 |
| Uptime Kuma | `uptime-kuma` | monitoring | 3001 |
| Vaultwarden | `vaultwarden` | productivity | 8222 |
| Stirling-PDF | `stirling-pdf` | productivity | 8085 |
| FileBrowser | `filebrowser` | storage | 8082 |
| OpenList | `openlist` | storage | 5244 |
| Syncthing | `syncthing` | storage | 8384 |
| Home Assistant | `homeassistant` | smarthome | 8123 |
| Nginx Proxy Manager | `npm` | network | 81 |
| Dozzle | `dozzle` | monitoring | 8888 |
| qBittorrent | `qbittorrent` | media | 8090 |
| Portainer CE | `portainer` | tools | 9000 |
| Homepage | `homepage` | tools | 3005 |
| Nextcloud | `nextcloud` | storage | 8088 |
| Immich | `immich` | media | 2283 |
| Paperless-ngx | `paperless-ngx` | productivity | 8010 |
| Navidrome | `navidrome` | media | 4533 |
| Open WebUI | `open-webui` | productivity | 3080 |
| n8n | `n8n` | productivity | 5678 |
| Memos | `memos` | productivity | 5230 |
| Actual Budget | `actual-budget` | productivity | 5006 |
| Beszel | `beszel` | monitoring | 8092 |
| FreshRSS | `freshrss` | tools | 8084 |
| IT-Tools | `it-tools` | tools | 8086 |
| Webtop (Linux desktop) | `webtop` | tools | 3015 |
| Apache Guacamole | `guacamole` | tools | 8089 |

Categories: productivity (7), tools (6), media (4), storage (4), monitoring (3), network (2), smarthome (1).

## Layout

```
index.json                 catalog (single file, all metadata)
apps/<id>/compose.yaml     runnable compose file
scripts/validate.py        schema/parse validation
```

## Catalog: `index.json`

```json
{
  "schema": 1,
  "name": "HomeCore Apps",
  "revision": "2026.12.24-1",
  "updated": "2026-12-24",
  "apps": [
    {
      "id": "jellyfin",
      "name": "Jellyfin",
      "category": "media",
      "tagline_tr": "…", "tagline_en": "…",
      "desc_tr": "…", "desc_en": "…",
      "icon": "play", "logo": "…", "tone": "violet",
      "default_port": 8096,
      "image": "jellyfin/jellyfin:latest",
      "path": "apps/jellyfin",
      "version": "12.4"
    }
  ]
}
```

| Field | Description |
|---|---|
| `id` | Unique id, same as the folder name |
| `name` | Display name |
| `category` | network · media · productivity · monitoring · storage · smarthome · tools |
| `tagline_tr` / `tagline_en` | One-line short description (card subtitle) |
| `desc_tr` / `desc_en` | Short paragraph description |
| `icon`, `tone` | HomeCore UI icon and color tone |
| `logo` (optional) | Logo slug |
| `default_port` | Default for `${PORT:-N}` |
| `image` | Main image (same as compose) |
| `path` | Stack folder (`apps/<id>`) |
| `version` | Latest stable app release (shown on cards; does not pin the image tag) |

## Version policy

- Channel-tagged images (`latest`, `stable`, `main`, `ubuntu-xfce`) stay current automatically; `docker compose pull` fetches the newest build.
- Version-pinned images — Immich `v4.0.1`, Uptime Kuma `2` — are watched weekly by Dependabot; updates arrive as PRs and must pass CI.
- Uptime Kuma had long been pinned on 1.x; it now tracks the 2.x line (2.5.13).
- `version` is the latest stable app release shown on store cards and in source comparisons; images still mostly follow `latest`/`stable` channels. Bump `revision` whenever you update version info.
- To pin a specific release, change the `image:` tag in the relevant `compose.yaml` (and the `image` field in `index.json`).

## Contributing: adding an app

1. Create `apps/<id>/compose.yaml` (`services:` + `image:`; host port `${PORT:-<default>}`).
2. Add the app to `index.json` → `apps`; required fields: `id`, `name`, `category`, `tagline_tr`, `tagline_en`, `desc_tr`, `desc_en`, `icon`, `tone`, `default_port`, `image`, `path`, `version`.
3. Do not reuse a default port (ports must be unique in the list).
4. Run `python3 scripts/validate.py`.
5. Open a PR; once CI passes, it's ready.

## Validation

```bash
python3 scripts/validate.py                              # schema + YAML + port + image rules
docker compose -f apps/jellyfin/compose.yaml config -q   # compose check for a single stack
```

CI (`.github/workflows/validate.yml`) runs `validate.py` on every push and PR.

## Language / Dil

Türkçe sürüm: [README.md](README.md)

---

This repository is a template catalog prepared for HomeCore. Images, names and trademarks of the listed applications belong to their respective owners and are subject to their own licenses and terms.
