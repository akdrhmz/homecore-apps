# HomeCore Apps

HomeCore'un kullandığı 27 uygulama şablonu — her biri **klasik bir Docker Compose stack'i**.
`apps/<id>/compose.yaml` dosyaları Dockge, Arcane ya da düz `docker compose` ile olduğu gibi çalışır;
HomeCore ek olarak `index.json`'dan ad, açıklama, kategori ve ikon bilgisini okur (kaynak olarak kullanılabilir).

## Kullanım

```bash
git clone https://github.com/akdrhmz/homecore-apps.git
cd homecore-apps/apps/jellyfin
docker compose up -d
```

- Varsayılan port: `index.json` → `apps[].default_port`.
- Portu değiştirmek için: `PORT=8196 docker compose up -d` (compose içinde `${PORT:-8096}` yazılı).
- Dockge/Arcane: `apps/` altındaki uygulama klasörünü stack olarak ekleyin — `compose.yaml` hazır.
- Veri: her stack kendi adlandırılmış volume'ünü kullanır; `docker compose down` silmez, `down -v` siler.
- Immich veritabanı parolası: `DB_PASSWORD` (varsayılan örnek değer; `DB_PASSWORD=... docker compose up -d` ile değiştirin).
- Kendi `.env` dosyanızı commit etmeyin (`.gitignore`'da).

## Yapı

```
index.json                 katalog (tek dosya, tüm meta)
apps/<id>/compose.yaml     çalıştırılabilir compose dosyası
```

`index.json` alanları:

| alan | açıklama |
|---|---|
| `id`, `name`, `category` | kimlik, görünen ad, kategori |
| `tagline_tr`, `tagline_en` | tek satır kısa açıklama |
| `desc_tr`, `desc_en` | uzun açıklama |
| `icon`, `logo`, `tone` | HomeCore arayüz ikonu/tonu |
| `default_port` | `${PORT:-<değer>}` varsayılanı |
| `image` | ana imaj (compose ile aynı) |
| `path` | compose klasörü (`apps/<id>`) |

## Doğrulama

```bash
python3 scripts/validate.py
```

CI (`.github/workflows/validate.yml`) her push/PR'da aynı betiği çalıştırır.

Yeni uygulama: `apps/<id>/compose.yaml` ekle (portlar `${PORT:-N}`), `index.json`'daki `apps` listesine kaydını ekle, doğrulamayı geçir.
