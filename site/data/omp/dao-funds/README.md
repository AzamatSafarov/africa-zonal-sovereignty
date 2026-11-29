# dao-funds — второй запросный слой

Дополнение к `../data/` (первый пакет) и к `C:/Crew/side/claude/africa-crypto/data/` (реестр 72).
Ничего из существующих данных не перезаписано.

Задача: добрать DAO, фонды и сети, которых не было в реестрах, с проверяемыми ссылками.

## Структура

```
data/
  initiatives_dao_funds_more.csv   86 строк: 35 DAO, 23 фонда, 7 акселераторов,
                                   6 грантовых программ, 15 сетей
  DAO_FUNDS_FINDINGS.md            10 находок, 5 неожиданных, чего нет и почему, смещения
notes/
  log.md                           каждый запрос, отказ, обход, итоговая статистика
  dedup_report.md                  сверка с 72 + 54 по нормализованному имени и URL
  snapshot_spaces.json             131 пространство Snapshot, найденное 92 терминами
  snapshot_evidence.json           числа по 28 пространствам: proposals, followers, дата
  candidates.json … candidates4    кандидаты по волнам
  candidates_verified.json         185 записей: статус, размер, sha256, raw path, вердикт
raw/pages/                         сохранённые страницы (slug + sha1(url)[:8])
scripts/
  harvest.py            вежливый загрузчик (1.2 с/хост, robots.txt, TLS-fallback)
  snapshot_discover.py  поиск пространств Snapshot по 92 терминам
  snapshot_evidence.py  выгрузка чисел и последнего предложения по кандидатам
  verify.py             проверка пачки URL, вердикты verified/thin/failed
  build_csv.py          сборка CSV (все данные из двух JSON выше, не из памяти)
  dedup.py              отчёт о пересечении с 72 + 54
```

## Три канала доказательств

1. **on-chain** (14 строк) — Snapshot GraphQL: число предложений, подписчиков, дата последнего.
2. **official** (64) — governance-форумы (Celo, NEAR, Arbitrum, Scroll, Sandbox) и сайты фондов.
3. **media** (8) — TechCabal, Web3 Africa, Mariblock, The Block; числа со ссылкой на статью.

## Воспроизвести

```bash
python scripts/snapshot_discover.py     # поиск пространств
python scripts/snapshot_evidence.py     # числа по кандидатам
python scripts/verify.py notes/candidates.json
python scripts/build_csv.py
python scripts/dedup.py
```

## Ограничения, которые надо держать в голове

- `treasury_address` **пуст во всех 86 строках** — Snapshot не отдаёт адрес казны, а угадывать нельзя.
  `treasury_usd` заполнен только там, где сумма названа публично (бюджет сезона, размер фонда,
  грантовый раунд), и в `note` сказано, что именно это за сумма.
- 35 DAO — это **35 англоязычных DAO**, видимых через Snapshot и Discourse. Франкофонная и
  лузофонная сцены не покрыты.
- Статус `thin` означает «страница открылась, но отдала JS-оболочку» — для таких строк источником
  служит статья, и это отмечено в `note`.
