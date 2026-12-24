# HomeCore Apps

HomeCore mağazasının kullandığı **27 uygulamanın Docker Compose şablonları** ve tek dosyalık kataloğu (`index.json`).
Her uygulama kendi klasöründe çalışır bir `compose.yaml` ile durur: `git clone` edip `docker compose up -d` demek yeterlidir.
HomeCore ise `index.json`'dan adı, açıklaması, kategorisi, ikonu ve varsayılan portunu okuyup mağaza kartı olarak gösterir.

- **Klasik Docker Compose:** özel söz dizimi yok; her klasör bağımsız bir stack.
- **Tek kaynak:** açıklama, port ve ikon bilgisi tek yerde, `index.json`'da; compose dosyalarında tekrar yok.
- **Çift dilli:** her uygulamanın Türkçe ve İngilizce tagline + açıklaması var.
- **Doğrulanmış:** CI her push ve PR'da 27 stack'i şema, YAML ve imaj kurallarına göre denetler.
- **Güncel:** imajlar çoğunlukla `latest`/`stable` kanalını izler; sürüme sabit olanlar Dependabot ile haftalık denetlenir.

## Hızlı başlangıç

```bash
git clone https://github.com/akdrhmz/homecore-apps.git
cd homecore-apps/apps/jellyfin
docker compose up -d
```

Tarayıcıda `http://localhost:8096`. Durdurmak için `docker compose down`; verileriyle birlikte silmek için `docker compose down -v`.
Yeni sürüm çekmek için: `docker compose pull && docker compose up -d`.

## Port, veri ve ortam değişkenleri

- Her web arayüzü portu compose içinde `${PORT:-<varsayılan>}` şeklindedir; `PORT=8196 docker compose up -d` ile değiştirilir.
- Varsayılan portlar `index.json` → `apps[].default_port` alanında (aşağıdaki listede de var).
- Kalıcı veriler adlandırılmış volume'lerde tutulur; stack'ler birbirinden bağımsızdır.
- Immich veritabanı parolası `DB_PASSWORD` değişkeniyle gelir (varsayılan örnek bir değer var; değiştirin).
- Kendi `.env` dosyanızı commit etmeyin (`.gitignore`'da).

## Uygulama listesi

| Uygulama | id | Kategori | Varsayılan port |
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
| Webtop (Linux Masaüstü) | `webtop` | tools | 3015 |
| Apache Guacamole | `guacamole` | tools | 8089 |

Kategoriler: productivity (7), tools (6), media (4), storage (4), monitoring (3), network (2), smarthome (1).

## Yapı

```
index.json                 katalog (tek dosya, tüm meta)
apps/<id>/compose.yaml     çalıştırılabilir compose dosyası
scripts/validate.py        şema/çözümleme doğrulaması
```

## Katalog: `index.json`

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

| Alan | Açıklama |
|---|---|
| `id` | Klasör adıyla aynı, tekil kimlik |
| `name` | Görünen ad |
| `category` | network · media · productivity · monitoring · storage · smarthome · tools |
| `tagline_tr` / `tagline_en` | Tek satır kısa açıklama (kart başlığı) |
| `desc_tr` / `desc_en` | Kısa paragraf açıklama |
| `icon`, `tone` | HomeCore arayüz ikonu ve renk tonu |
| `logo` (opsiyonel) | Logo kısayolu |
| `default_port` | `${PORT:-N}` varsayılanı |
| `image` | Ana imaj (compose ile aynı) |
| `path` | Stack klasörü (`apps/<id>`) |
| `version` | Son kararlı uygulama sürümü (kartta gösterilir; imaj etiketini sabitlemez) |

## Sürüm politikası

- Kanal etiketi taşıyan imajlar (`latest`, `stable`, `main`, `ubuntu-xfce`) otomatik güncel kalır; `docker compose pull` en son sürümü getirir.
- Sürüme sabit imajlar — Immich `v4.0.1`, Uptime Kuma `2` — Dependabot ile haftalık denetlenir; yeni sürüm PR olarak gelir ve CI'dan geçer.
- Uptime Kuma uzun süre 1.x'te sabitliydi; 2.x serisine alındı (2.5.13).
- `version`, mağaza kartında ve kaynak karşılaştırmasında gösterilen son kararlı uygulama sürümüdür; imajlar çoğunlukla `latest`/`stable` kanalını izlemeye devam eder. Sürüm bilgisini güncellediğinizde `revision` değerini de artırın.
- Belirli bir sürüme sabitlemek isterseniz ilgili `compose.yaml` içindeki `image:` etiketini değiştirin (`index.json`'daki `image` alanını da güncelleyin).

## Katkı: yeni uygulama eklemek

1. `apps/<id>/compose.yaml` oluştur (`services:` + `image:`; host portu `${PORT:-<varsayılan>}`).
2. Uygulamayı `index.json` → `apps` listesine ekle; zorunlu alanlar: `id`, `name`, `category`, `tagline_tr`, `tagline_en`, `desc_tr`, `desc_en`, `icon`, `tone`, `default_port`, `image`, `path`, `version`.
3. Çakışan varsayılan port seçme (listedeki portlar tekil olmalı).
4. `python3 scripts/validate.py` çalıştır.
5. PR aç; CI doğrulaması geçince hazır.

## Doğrulama

```bash
python3 scripts/validate.py                              # şema + YAML + port + imaj kuralları
docker compose -f apps/jellyfin/compose.yaml config -q   # tek stack için compose doğrulaması
```

CI (`.github/workflows/validate.yml`) her push ve PR'da `validate.py`'yi çalıştırır.

## Dil / Language

English version: [README.en.md](README.en.md)

---

Bu depo HomeCore için hazırlanmış bir şablon kataloğudur. Listelenen uygulamaların imajları, adları ve markaları kendi sahiplerinin lisans ve koşullarına tabidir.
