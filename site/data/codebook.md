# Codebook

Версия 1.0 · 29.11.2026.

## 1. Панель `panel_2013_2026.csv`

Единица: страна × год. 19 стран, 2013-2026, 173 заполненные строки из 266 возможных.

| Поле | Тип | Значение |
|---|---|---|
| `country` | строка | английское название |
| `code` | строка | ISO2 |
| `region` | категория | Southern, Eastern, Western, Northern |
| `cfa` | 0/1 | страна зоны CFA |
| `year` | 2013-2026 | год наблюдения |
| `regime` | категория | `prohibitive`, `restrictive`, `drafting`, `sandbox`, `licensing`, `open` |
| `score` | 0-5 | ordinal: 0 запрет, 1 ограничение, 2 разработка, 3 песочница, 4 лицензирование, 5 открытый |
| `confidence` | категория | `sourced` (акт/регулятор), `reported` (медиа/обзор) |
| `note` | текст | событие или формулировка; пусто, если нет примечания |

Пропуск строки = нет наблюдения. Это не ноль. Межстрановые средние по годам смещены ростом покрытия: 3 наблюдения в 2013, 19 в 2026.

Шкала ординальная. Расстояния между категориями не равны; ordered logit оценивает вероятность более высокой категории, а не среднее по шкале.

## 2. 54 юрисдикции `regimes_54_2026.csv`

Источник: CV VC African Blockchain Report 2025, p. 53 (вклад Yellow Card), по состоянию на апрель 2026. Это отраслевая классификация, не официальный реестр и не шестиуровневая панель.

| `status` | Смысл | Стран |
|---|---|---|
| `legal` | есть статутный или регуляторный режим для виртуальных активов и/или VASP-лицензирования | 15 |
| `uncertain` | нет запрета и нет обязывающего решения регулятора о незаконности | 31 |
| `implicit` | нет общего запрета, но циркуляры/ FX/публичные notices ограничивают банковское обслуживание или платежи | 5 |
| `absolute` | статутный запрет общего применения с практикой принуждения | 3 |

Поле `count_group` - размер группы, `definition` - определение источника, `as_of` - дата среза.

## 3. Сверка `crosswalk_19_2026.csv`

Сопоставляет 19 стран панели с классификацией 54. Поля: `panel_2026_score`, `panel_2026_regime`, `cvvc_status`, `cvvc_status_ru`, `note`.

Важно: `legal` в CV VC означает «рамка в силе», а не «лицензии выданы». Поэтому Нигерия, Гана, Зимбабве и Камерун могут быть `legal` при оценке панели 1-2. Это не обязательно ошибка, а разное определение. Пометки «внешняя сверка» отмечают случаи, где стоит перепроверить код (Гана, Марокко, Тунис).

## 4. Инициативы `initiatives.csv`

Единица: документированная инициатива. 72 записи; это срез, не перепись.

| Поле | Значение |
|---|---|
| `id` | C - компания, H - историческая компания, N - сетевое государство/организация, D - DAO, V - фонд, P - политика |
| `name` | название |
| `country_iso` | ISO2; `AF` - панафриканская, `GL` - глобальная, `CH` - Швейцария |
| `country_en`, `country_ru` | подписи |
| `year` | год инициативы/сделки/акта; пусто, если источник не даёт даты |
| `founded` | год основания компании, если известен |
| `category` | `company`, `network`, `dao`, `venture`, `policy` |
| `subcategory` | подтип из источника |
| `section` | раздел отчёта CV VC для 28 компаний |
| `description` | краткое описание |
| `amount_usd` | размер последней сделки 2025 для компаний CV VC; не сумма всех раундов |
| `hq` | штаб-квартира, если указана |
| `source`, `source_url` | источник и ссылка |
| `confidence` | `official`, `industry-report`, `network-state-db`, `media` |
| `note` | оговорка |

28 компаний 2025 года: сумма последних сделок $89,5 млн; в отчёте итог $90,1 млн за 28 сделок (округление/нераскрытые суммы). Панафриканские компании не привязаны к одной стране на карте; они в отдельной строке `AF`.

## 5. Аудит `audit_37.csv`

37 несущих записей: 12 licensing, 10 sandbox, 5 hubs, 10 edges. `verdict`: CONFIRMED, PARTLY, WRONG, UNVERIFIABLE. `note` - исправленная формулировка; `source` - открытые ссылки. Итог: 13/12/5/7.

## 6. Литература `literature_15.csv`

15 методов/работ с DOI/URL. Поля: `n`, `citation`, `doi_url`, `method`, `n_studies`, `finding`. Строка 7 в исходном brief помечена как predatory venue; строка 15 - серая литература (dissertation).

## 7. Метрики `adoption_metrics.csv`

Ранги и объёмы. `source_url` обязателен. Основные поправки:
- Нигерия: 2024 ранг 2 (CV VC, Chainalysis 2024), 2025 ранг 6 (Chainalysis 2025), 2026 ранг 3 (Chainalysis 2026).
- ЮАР: 2026 ранг 9.
- Эфиопия: 2025 ранг 12.
- 54 юрисдикции: 15/31/5/3.
- CV VC 2025: $90,1 млн / 28 сделок; 5,3% венчурного финансирования Африки.

## 8. Источники `sources.csv`

`title`, `url`, `type`, `used_for`, `accessed`. Типы: official, industry-report, database, audit, literature, media. Дубликаты URL слиты; `used_for` перечисляет, где источник использован.

## 9. Пропуски и правила

- Не подставлять ноль вместо отсутствующего наблюдения.
- Не смешивать 54-страновой статус с шестиуровневой панелью.
- Не считать `annual funding` суммой всех раундов компании.
- Не публиковать `reported` как `sourced`.
- Любая правка панели - через `corrections.csv` с источником.


## 10. MetLabs `metlabs_africa.csv`

7 строк. `jurisdiction`, `code`, `status` (favorable / neutral / restrictive), `score` (пусто у Кении и Марокко), `rank`, `clarity`, `access`, `tokenization`, `services`, `authorities`, `gate`, `confidence`, `last_regulatory_change`, `guide_url`. Это независимая оценка MetLabs, не панель. Пустой балл не равен нулю. В `crosswalk_19_2026.csv` добавлены `metlabs_score`, `metlabs_status`, `metlabs_in`; у 12 стран `metlabs_in=0` и в таблице пишется «нет в индексе».

## 11. CPM `cpm_events.csv`

26 строк: `slug`, `title`, `date`, `year`, `country_iso`, `url`. `country_iso` может быть `WAEMU` (Западная Африка / BCEAO) или `PAN` (пан-африканские). Источник - Law Lab Africa / Crypto Policy Monitor; группировать по стране, внутри по дате убыванием.

## 12. Официальные документы `official_docs.csv` и `official_docs_quotes.csv`

`official_docs.csv`: 10 строк; `country_iso`, `institution`, `doc_type`, `title`, `year`, `url`, `pages`, `mentions_crypto`, `mentions_zones`, `mentions_sovereignty`, счётчики `n_crypto`, `n_virtual_asset`, `n_blockchain`, `n_stablecoin`, `n_dlt`, `n_sandbox`, `n_zone`, `n_sovereignty`, `n_hub`, `status`. Это первичные тексты, счётчики по тексту; не оценка режима.

`official_docs_quotes.csv`: 30 строк; `country_iso`, `title`, `keyword`, `quote`, `url`; цитаты по предложениям. Для страницы отобраны 1-2 на страну; все 30 доступны в раскрывающемся блоке. У Руанды в политике по ИИ нет крипто/блокчейна - это отрицательное свидетельство, а не пропуск.

## 13. Острова `islands_2.json`

2 записи: `MU` (57.5012, -20.1654) и `SC` (55.4518, -4.6191), `timeline` по годам. Natural Earth 110m не содержит этих объектов, поэтому на карте это маркеры, а не полигоны. Маркер окрашивается по текущему уровню; клик открывает ту же карточку страны; при смене года цвет меняется, маркер не исчезает.

## 14. Объединённый реестр инициатив `initiatives_merged.csv`

195 строк. Ключевые поля: `id`, `name`, `country_iso`, `scope` (`country`, `pan-african`, `global`), `year`, `category` (`company`, `state`, `capital`, `network`, `dao`), `subcategory`, `kind` (исходный подтип), `description`, `amount_usd` (только если источник называет сумму), `source`, `source_url`, `confidence`. Панафриканские записи имеют `country_iso=AF`; приписывать их одной стране нельзя. Пустой `amount_usd` не равен нулю.

## 15. Деньги 2025 `money_by_country_2025.csv`

7 строк: страна, число сделок, сумма. Считается из `initiatives_merged.csv` скриптом `tools/build_package.py`: только строки с `year=2025` и непустым `amount_usd`. Строка `AF` - десять панафриканских сделок; они не раскладываются по странам. Сумма всех строк 89,5 млн долларов, в отчёте CV VC 90,1 млн; разница - округление в источнике.

## 16. Документы по годам `documents_by_year.csv`

14 строк, 2013-2026: `year`, `documents`. Считается из `omp/documents.csv`. Ноль означает, что в пакете нет документов этого года, а не что их не было. Рост после 2023 частично отражает доступность свежих источников.

## 17. События хронологии `timeline_events.csv`

10 строк: `year`, `name_ru`, `name_en`, `type` (`market`, `regulation`, `policy`, `ban`), `place`, `description_ru`, `source`, `source_url`. Это датированные события, а не панель. Где публичного URL нет, `source_url` пуст и указан только источник; пустое поле не означает отсутствие события.

## 18. Второй слой `omp2/`

- `licences_19.csv`: `iso`, `country`, `regulator`, `legal_basis`, `law_date`, `commencement_date`, `register_public` (`yes`/`partial`/`no`/`not_found`), `licences_issued`, `licences_pending`, `first_licence_date`, `register_url`, `last_checked`, `note`. `not_found` в числовых полях значит, что число не опубликовано, а не ноль. Assessment на Сейшелах - заявка, не лицензия.
- `deals_2020_2024.csv`: `year`, `company`, `country_iso`, `scope`, `round`, `amount_usd`, `investors`, `source_url`, `source_type`, `note`. Суммы как опубликованы, без пересчёта.
- `deals_year_totals.csv`: годовые итоги CV VC. 2020 года нет: отчёт не даёт итог, есть только две сделки на $3 млн в `deals_2020_2024.csv`.
- `rhetoric_quotes.csv`: `doc_id`, `iso`, `year`, `doc_type`, `quote_original`, `claim_type` (`hub`, `licence`, `sovereignty`, `ban`, `zone`, `not_found`), `page_or_section`, `url`, `status`. Число цитат зависит от числа документов по стране.
- `lag_law_rules_licence.csv`: даты и лаг в днях. Отрицательный лаг значит, что лицензирование началось раньше акта (Нигерия, инкубация SEC).
- `covariates_19.csv`: `iso`, `iso3`, `year`, `variable`, `value`, `unit`, `source`, `url`, `status`. Пропуск не равен нулю.
- `dao_treasuries.csv`: `proposals_count`, `followers`, `unique_voters`, `treasury_address`, `treasury_usd`, `owners`, `threshold`, `nonce`. `unique_voters` Snapshot не отдаёт, поэтому `not_found`. Баланс Celo Africa DAO - стейблкоин USDM, не отмеченный к рынку.
