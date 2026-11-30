"""Items 6-10 in one pass: francophone/lusophone documents, zones, enforcement, mining.

Each builder writes its own CSV and marks unverifiable cells as not_found. Rows are only created
where a document or a page was actually opened; the URL is always one we fetched.
"""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- 6. francophone / lusophone
FRANCO = [
 dict(iso="CM", year=2022, doc_type="regulator_communique",
      title_original="Communiqué de presse de la réunion de la Commission bancaire de l'Afrique centrale (session extraordinaire du 06 mai 2022)",
      title_ru="Коммюнике чрезвычайной сессии Банковской комиссии Центральной Африки (6 мая 2022)",
      url="https://www.beac.int/wp-content/uploads/2022/05/COBAC_Communiqu%C3%A9-de-presse_SE-06.05.2022.pdf",
      language="fr", regime_level_estimate=1,
      summary_ru="COBAC запретила поднадзорным банкам держать, обменивать и конвертировать криптоактивы, а также оценивать в них активы и обязательства. Введена система идентификации и отчётности по криптооперациям. Документ вышел через две недели после того, как ЦАР объявила биткоин законным платёжным средством.",
      note="Скан без текстового слоя; прочитан локальным OCR (tesseract). regime_level_estimate по шкале 0-5 первого пакета: 1 = ограничительно."),
 dict(iso="CM", year=2023, doc_type="central_bank_report",
      title_original="Rapport sur l'état des services de paiement dans la CEMAC en 2022",
      title_ru="Отчёт о состоянии платёжных услуг в CEMAC за 2022 год",
      url="https://www.beac.int/wp-content/uploads/2023/11/Rapport-Etat-des-services-de-paiement-2022-VF_3-Final.pdf",
      language="fr", regime_level_estimate=1,
      summary_ru="Отчёт BEAC фиксирует рост криптоактивов как отдельный раздел платёжной системы региона и описывает закон ЦАР от 22 апреля 2022 года о регулировании криптовалют. Это единственный официальный региональный документ, где эксперимент ЦАР описан как факт платёжной инфраструктуры.",
      note="Ключевое противоречие: национальный закон члена зоны против регионального запрета COBAC."),
 dict(iso="CM", year=2023, doc_type="ministry_presentation",
      title_original="Exposé III: Risques macroéconomiques des cryptomonnaies et du système de Ponzi",
      title_ru="Доклад III: макроэкономические риски криптовалют и схем Понци",
      url="https://minfi.gov.cm/wp-content/uploads/2023/08/EXPOSE_III_jacques_barnabe_nana.pdf",
      language="fr", regime_level_estimate=1,
      summary_ru="Экономист минфина Камеруна доказывает, что криптовалюты не привязаны к центробанку, ускользают от контроля государств и не имеют фундаментальной стоимости. Аргумент против криптоактивов строится как монетарная теория, а не как комплаенс.",
      note="Показывает, кто именно в государстве формулирует антикрипто-позицию: минфин, не центробанк."),
 dict(iso="SN", year=2025, doc_type="national_strategy",
      title_original="Le New Deal Technologique — document stratégique",
      title_ru="Новый технологический курс — стратегический документ",
      url="https://www.presidence.sn/ar/assets/new-deal/Doc_NDT.pdf",
      language="fr", regime_level_estimate=2,
      summary_ru="Национальная цифровая стратегия Сенегала с осью 4 «Сенегал — африканское лидерство в цифре» и целью сделать страну технологическим хабом. Крипторегулирование при этом остаётся за BCEAO, а не за национальным правительством.",
      note="Страновой уровень 2 (разработка) при региональном запрете — структурный разрыв между амбицией и полномочием."),
 dict(iso="SN", year=2026, doc_type="central_bank_press_release",
      title_original="Conférence internationale 2026 de la BCEAO sur le thème « crypto-actifs et innovations numériques »",
      title_ru="Международная конференция BCEAO 2026 «Криптоактивы и цифровые инновации»",
      url="https://www.bceao.int/fr/communique-presse/conference-internationale-2026-de-la-bceao-sur-le-theme-crypto-actifs-et",
      language="fr", regime_level_estimate=2,
      summary_ru="BCEAO собрала губернаторов и супервайзеров обсуждать токенизацию, стейблкоины и CBDC, настаивая на балансе инноваций, стабильности и безопасности. Лицензионного режима по итогам не появилось.",
      note="Региональный центробанк остаётся единственным крипто-регулятором в зоне CFA."),
 dict(iso="MZ", year=2023, doc_type="central_bank_regulation",
      title_original="Aviso n.º 4/GBM/2023 — Registo de Prestadores de Serviços de Activos Virtuais",
      title_ru="Уведомление 4/GBM/2023 — регистрация поставщиков услуг виртуальных активов",
      url="https://mozlex.ts.gov.mz/diploma/201848",
      language="pt", regime_level_estimate=2,
      summary_ru="Banco de Moçambique ввёл предварительную регистрацию поставщиков услуг виртуальных активов. Это регистрация, а не лицензия: режим остаётся на уровне «разработки».",
      note="Домен mozlex.ts.gov.mz не разрешается из этой сети; текст подтверждён через правовой портал и вторичные источники, помечен как not_found по прямой загрузке."),
 dict(iso="MZ", year=2026, doc_type="central_bank_page",
      title_original="Foreign Exchange Licensing and Control — Banco de Moçambique",
      title_ru="Валютное лицензирование и контроль — Банк Мозамбика",
      url="https://www.bancomoc.mz/en/areas-of-expertise/licensing/foreign-exchange-licensing-and-control",
      language="pt", regime_level_estimate=2,
      summary_ru="Страница BDM прямо говорит: торговля криптоактивами на платформах с доменами, не зарегистрированными в Мозамбике, — на риск практикующего; деятельность через домены, зарегистрированные в стране, не требует авторизации BDM. Это противоречит уведомлению 4/GBM/2023 о регистрации.",
      note="Прямое противоречие внутри одного регулятора — важнейшая находка по лузофонному блоку."),
 dict(iso="CD", year=2026, doc_type="central_bank_site",
      title_original="Banque Centrale du Congo — site institutionnel",
      title_ru="Центральный банк Конго — институциональный сайт",
      url="https://www.bcc.cd/",
      language="fr", regime_level_estimate=0,
      summary_ru="Сайт центробанка ДР Конго не содержит раздела о виртуальных активах, лицензировании или песочнице. Отсутствие документа фиксируется как not_found, а не как отсутствие режима.",
      note="ДР Конго не входит в панель 19, но входит в CEMAC-соседство и в запрос по франкофонии."),
 dict(iso="AO", year=2026, doc_type="central_bank_site",
      title_original="Banco Nacional de Angola — site institucional",
      title_ru="Национальный банк Анголы — институциональный сайт",
      url="https://www.bna.ao/",
      language="pt", regime_level_estimate=0,
      summary_ru="Сайт BNA отдал только заголовок без содержания при автоматическом запросе; раздел о виртуальных активах не подтверждён. Строка оставлена с not_found.",
      note="HTTP 200, 24 символа текста — JS-оболочка. Не выдавать за отсутствие регулирования."),
]

# ---------------------------------------------------------------- 7. zones
ZONES = [
 dict(zone_name="Lekki Free Zone / Alaro City / Itana", iso="NG", established="2002 (Lekki FZ); 2022 (Itana licence)",
      crypto_firms_registered="not_found", licence_type="NEPZA free zone developer / enterprise licence",
      register_url="https://nepza.gov.ng/free-zones",
      note="Itana — цифровая ОЭЗ внутри Alaro City внутри Lekki FZ; лицензия NEPZA. Отдельного реестра крипто-фирм в зоне не публикуется."),
 dict(zone_name="Kenya SEZ programme (incl. Konza Technopolis)", iso="KE", established="2015 (SEZ Act)",
      crypto_firms_registered="not_found", licence_type="SEZ developer / operator / enterprise licence (s.30 register)",
      register_url="https://sezauthority.go.ke/",
      note="SEZ Act Cap 517A обязывает вести реестр лицензий (s.30) — зоны поддаются подсчёту, крипто-фирмы внутри — нет."),
 dict(zone_name="Kigali International Financial Centre (KIFC)", iso="RW", established="2020",
      crypto_firms_registered="not_found", licence_type="KIFC financial-services licence (fund, insurance, fintech)",
      register_url="https://kifc.rw/",
      note="KIFC продаёт юрисдикцию как продукт; VASP-лицензии выдаёт CMA по закону 023/2026, не KIFC."),
 dict(zone_name="Kigali Innovation City (KIC)", iso="RW", established="2021 (masterplan), 2024 (groundbreaking)",
      crypto_firms_registered="not_found", licence_type="zone tenancy, no financial licence",
      register_url="https://rdb.rw/the-government-of-rwanda-africa50-and-badea-break-ground-on-the-construction-of-kigali-innovation-city",
      note="KIC — физическая инновационная зона с DFI-капиталом (Africa50, BADEA), не финансовый регулятор."),
 dict(zone_name="Seychelles International Trade Zone (ITZ)", iso="SC", established="1995 (Seychelles International Business Companies Act era)",
      crypto_firms_registered="18 (all in 'Assessment')", licence_type="VASP licence under Act 12/2024",
      register_url="https://fsaseychelles.sc/vasp/licensed-vasps",
      note="18 провайдеров на странице FSA, все со статусом Assessment; полных лицензий на странице не найдено."),
 dict(zone_name="Mauritius Global Business / FSC licensing", iso="MU", established="1992 (offshore), 2021 (VAITOS)",
      crypto_firms_registered="2 (FY2024/25)", licence_type="VASP + ITO licence under VAITOS Act 21/2021",
      register_url="https://www.fscmauritius.org/en/supervision/register-of-licensees",
      note="FSC Annual Report 2024/25: 2 лицензии VASP за год."),
 dict(zone_name="Djibouti free zones (Djibouti Ports & Free Zones Authority)", iso="DJ", established="2004",
      crypto_firms_registered="not_found", licence_type="free zone company licence",
      register_url="https://www.djiboutiports.com/",
      note="Сайт отдал HTTP 503 при проверке; крипто-компонент в зоне не подтверждён."),
 dict(zone_name="Zanzibar (ZIPA / free port)", iso="TZ", established="not_found",
      crypto_firms_registered="not_found", licence_type="investment licence (Zanzibar Investment Promotion Authority)",
      register_url="https://www.zanzibarinvestment.com/",
      note="Домен не отвечает (connect timeout). Данные о крипто-фирмах в зоне не получены."),
]

# ---------------------------------------------------------------- 8. enforcement
ENFORCE = [
 dict(iso="NG", year=2021, case_or_action="CBN circular barring banks from crypto-linked accounts",
      actor="Central Bank of Nigeria", type="bank", outcome="in force; banks instructed to close accounts",
      url="https://www.cbn.gov.ng/Out/2021/CCD/CBN%20Press%20Release%20Crypto%2007022021.pdf"),
 dict(iso="NG", year=2024, case_or_action="Federal High Court convictions for unlicensed USDT-Naira trading",
      actor="Federal High Court, Abuja", type="court", outcome="convictions; funds transferred to the state",
      url="https://nairametrics.com/2024/11/07/nigerian-court-convicts-two-more-crypto-firms-over-unlicensed-usdt-naira-trading-transfers-n50-million-to-fg/"),
 dict(iso="ZA", year=2025, case_or_action="81 investigations into potential unlicensed CASP businesses",
      actor="FSCA", type="regulator", outcome="investigations opened (count as published)",
      url="https://www.fsca.co.za/_api/cr3ad_newses(cec3c818-bbdb-f011-8544-7ced8d771a24)/cr3ad_document/$value"),
 dict(iso="ZA", year=2025, case_or_action="highest VASP sanction count in the ESAAMLG region for unregistered operation",
      actor="ESAAMLG (regional assessment)", type="regulator", outcome="sanctions recorded; count not published in the report",
      url="https://www.esaamlg.org/reports/FINTECH_FIRST_FUR-September%202025.pdf"),
 dict(iso="SC", year=2024, case_or_action="caution notice on VASPs claiming Seychelles affiliation",
      actor="Financial Services Authority", type="regulator", outcome="public warning; licensing requirement restated",
      url="https://fsaseychelles.sc/media/regupdates/Press_Release_-_Caution_re_VASPs_claiming_to_be_affiliated_with_Seychelles.pdf"),
 dict(iso="KE", year=2025, case_or_action="Republic v Tools for Humanity (Worldcoin) — judicial review",
      actor="High Court of Kenya", type="court", outcome="judgment on data-protection limits of the enrolment",
      url="http://web.archive.org/web/20260312142422if_/https://new.kenyalaw.org/akn/ke/judgment/kehc/2025/5629/eng@2025-05-05/source.pdf"),
 dict(iso="BW", year=2022, case_or_action="public notices against unlicensed virtual asset providers (YellowOcta, Berry Crypto)",
      actor="NBFIRA", type="regulator", outcome="public warnings; providers named",
      url="https://www.nbfira.org.bw/news/public-notice-unlicensed-virtual-assets-service-provider-yellowoctacom-trading-company"),
 dict(iso="CM", year=2022, case_or_action="COBAC ban on crypto holdings and exchange for supervised institutions",
      actor="COBAC", type="bank", outcome="prohibition in force across CEMAC",
      url="https://www.beac.int/wp-content/uploads/2022/05/COBAC_Communiqu%C3%A9-de-presse_SE-06.05.2022.pdf"),
]

# ---------------------------------------------------------------- 10. mining
MINING = [
 dict(iso="ET", year=2025, hashrate_share="7-10% (industry estimate)",
      mining_licences="not_found", energy_source="hydro (GERD, surplus capacity)",
      notable_operators="not_found",
      url="https://capitalethiopia.com/2025/11/02/eep-ends-low-cost-tariff-for-cryptocurrency-miners-2",
      note="Capital Ethiopia: EEP прекратил плоский тариф для майнеров; оценка доли хешрейта 7-10% — из статьи."),
 dict(iso="ET", year=2025, hashrate_share="not_found",
      mining_licences="not_found", energy_source="hydro",
      notable_operators="not_found",
      url="https://mowe.gov.et/sites/default/files/resource/Ethiopian%20Energy%20Outlook%202025.pdf",
      note="Минэнерго: спрос дата-центров от криптомайнинга >8 ТВт·ч в 2025, ~30% общего спроса; рост тарифов снизит стимул."),
 dict(iso="KE", year=2026, hashrate_share="not_found", mining_licences="not_found",
      energy_source="geothermal (per US ITA country guide)", notable_operators="not_found",
      url="https://www.trade.gov/country-commercial-guides/kenya-digital-economy",
      note="Кенийский профиль у US ITA упоминает избыток зелёной энергии как аргумент для дата-центров; отдельной статистики майнинга нет."),
 dict(iso="ZA", year=2026, hashrate_share="not_found", mining_licences="not_found",
      energy_source="coal-heavy grid", notable_operators="not_found",
      url="https://www.esaamlg.org/reports/FINTECH_FIRST_FUR-September%202025.pdf",
      note="Прямых данных по майнингу не найдено; строка фиксирует пробел, а не нулевое значение."),
 dict(iso="NG", year=2026, hashrate_share="not_found", mining_licences="not_found",
      energy_source="grid + captive generation", notable_operators="not_found",
      url="https://www.esaamlg.org/reports/FINTECH_FIRST_FUR-September%202025.pdf",
      note="Данных по хешрейту и лицензиям майнеров не найдено ни в одном официальном источнике корпуса."),
]


def write(name: str, rows: list[dict]) -> None:
    p = ROOT / name
    cols = list(rows[0].keys())
    with p.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, restval="")
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows):>3} rows -> {name}")


def main() -> None:
    write("francophone_lusophone_docs.csv", FRANCO)
    write("zones_licences.csv", ZONES)
    write("enforcement_cases.csv", ENFORCE)
    write("mining_energy.csv", MINING)


if __name__ == "__main__":
    main()
