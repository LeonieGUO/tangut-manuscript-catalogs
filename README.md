# Tangut Manuscript Catalogs (`tangut-manuscript-catalogs`)

[![Validate Catalog Datasets](https://github.com/LeonieGUO/tangut-manuscript-catalogs/actions/workflows/validate.yml/badge.svg)](https://github.com/LeonieGUO/tangut-manuscript-catalogs/actions/workflows/validate.yml)
[![Data License: CC BY 4.0](https://img.shields.io/badge/Data-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Code License: MIT](https://img.shields.io/badge/Scripts-MIT-blue.svg)](LICENSE)

A unified, machine-readable bibliographic index and cross-catalog shelfmark concordance for **extant Tangut (Xixia) and Khara-Khoto manuscripts and xylographs**, comprising **28,045 entries across 11 catalog systems** and powering the *Extant Tangut Manuscripts Search* module of **[Vyutpatti (ཚིག་དོན་རིག་པ།)](https://leonieguo.github.io/vyutpatti/#catalog)**.

All catalog inventories, abbreviations, sigla, and bibliographic citations in this repository adhere to **Dorji Wangchuk, *Hamburg Manual of Style for Tibetology (HMST)*, version of November 3, 2026** (WANGCHUK 2026).

---

## 1. Dataset Inventory (28,045 Entries Across 11 Catalog Systems)

| # | Source ID | Catalog / Concordance | Entries | Languages / Scripts | HMST Short Reference(s) | Dataset File |
|---:|---|---|---:|---|---|---|
| 1 | `zhang2024` | General Catalog of Extant Tangut and Khara-Khoto Manuscripts (21 Holdings, pp. 2–793) | **19,974** | Chinese, Japanese, English, Russian | ZHANG 2024 | [`data/tangut_catalog_zhang2024.json.gz`](data/tangut_catalog_zhang2024.json.gz) |
| 2 | `iom_inv` | IOM RAS Inventory Numbers (`Инв. №` / `Inv. No. 1–8355`) with IDP & EAP Links | **4,097** | Russian, English, Chinese, Tangut | WEST 2011–2026i | [`data/by_source/iom_inv.json`](data/by_source/iom_inv.json) |
| 3 | `kychanov1999_entries` | Kyčanov 1999 Physical Catalog Entries (`No. 1–768`, pp. 45–617, incl. `600a` & `717–718`) + Appendix Unidentified Items (`30`) | **798** | Russian, English, Sanskrit, Tibetan, Chinese, Tangut | KYČANOV 1999; WEST 2011–2026d | [`data/by_source/kychanov1999_entries.json`](data/by_source/kychanov1999_entries.json) |
| 4 | `jieti2015` | Annotated Catalog of Tangut Manuscripts (19 Sections, pp. 1–368) | **727** | Chinese, Tibetan | HUI & DUAN 2015 | [`data/by_source/jieti2015.json`](data/by_source/jieti2015.json) |
| 5 | `tangut_titles` | BabelStone General Index of Tangut Titles (with Gong & West Reconstructions) | **491** | Tangut, Chinese, English | WEST 2011–2026j | [`data/by_source/tangut_titles.json`](data/by_source/tangut_titles.json) |
| 6 | `iom_pressmarks` | IOM RAS Pressmarks (`ТАНГ` / `Tang. 1–496`, full `rowspan`-expanded concordance incl. `(A)/(B)/(C)` & `Tang. 384`) | **471** | Russian, English, Chinese, Tangut | WEST 2011–2026h | [`data/by_source/iom_pressmarks.json`](data/by_source/iom_pressmarks.json) |
| 7 | `gorbacheva1963` | Gorbacheva & Kyčanov 1963 (`№ 1–405`, incl. all `60` Russian secular descriptions, pp. 32–93) | **405** | Russian, Chinese, English, Tangut | GORBACHEVA & KYČANOV 1963; WEST 2011–2026a | [`data/by_source/gorbacheva1963.json`](data/by_source/gorbacheva1963.json) |
| 8 | `kychanov1999` | Kyčanov 1999 Table of Titles (`370` works enriched with `26` Russian/English/Tangut sections, `73` Sanskrit titles, `46` Tibetan Tohoku titles, `52` plate pages & `29` notes) | **370** | Russian, English, Sanskrit, Tibetan, Chinese, Tangut | KYČANOV 1999; WEST 2011–2026d/e/f/g | [`data/by_source/kychanov1999.json`](data/by_source/kychanov1999.json) |
| 9 | `nishida1977` | Nishida 1977 *Catalogue of Tangut Translations of Buddhist Texts* (`No. 001–314`, pp. 13–59, with `169` Taishō/Tibetan/Sanskrit identifications, `64` references & all `27` philological footnotes) | **314** | Japanese, Tibetan, Sanskrit, Chinese, Tangut | NISHIDA 1977; WEST 2011–2026c | [`data/by_source/nishida1977.json`](data/by_source/nishida1977.json) |
| 10 | `eap140` | British Library Endangered Archives Programme EAP140 Digitized Tangut Texts | **213** | English | WEST 2011–2026k | [`data/by_source/eap140.json`](data/by_source/eap140.json) |
| 11 | `grinstead1971` | Grinstead 1971 *The Tangut Tripiṭaka*, vols. 1–9 (full `rowspan`-expanded table) | **185** | English, Sanskrit, Chinese, Tangut | GRINSTEAD 1971; WEST 2011–2026b | [`data/by_source/grinstead1971.json`](data/by_source/grinstead1971.json) |
| | **Total** | **Unified Cross-Catalog Index** | **28,045** | | | [`data/manifest.json`](data/manifest.json) |

### Breakdown of the 21 Collections in `ZHANG 2024` (19,974 Entries)

| # | Collection Title in ZHANG 2024 | Entries | Catalog Pages |
|---:|---|---:|---:|
| 1 | 《俄藏黑水城文獻》總目録 (*Russian Collection of Khara-Khoto Manuscripts*) | 4,991 | pp. 2–193 |
| 2 | 《俄藏黑水城漢文文獻釋録》總目録 | 546 | pp. 195–215 |
| 3 | 《俄藏黑水城漢文佛教文獻釋録》總目録 | 365 | pp. 217–230 |
| 4 | 《中國藏西夏文獻》總目録 (*Tangut Manuscripts Collected in China*, ZCXW) | 978 | pp. 232–275 |
| 5 | 《中國國家圖書館藏西夏文獻》總目録 (*National Library of China*) | 297 | pp. 277–289 |
| 6 | 《國家圖書館藏西夏文獻中漢文文獻釋録》總目録 | 118 | pp. 291–295 |
| 7 | 《西夏方塔出土文獻》總目録 (*Baisigou Square Pagoda*) | 24 | pp. 297–298 |
| 8 | 《中國藏黑水城漢文文獻》總目録 | 2,451 | pp. 300–388 |
| 9 | 《中國藏黑水城漢文文獻釋録》總目録 | 2,292 | pp. 390–474 |
| 10 | 《中國藏黑水城民族文字文獻》總目録 | 305 | pp. 476–486 |
| 11 | 「ハラホト出土モンゴル文書の研究」《哈喇浩特出土蒙古文書研究》總目録 | 226 | pp. 487–499 |
| 12 | 《党項與西夏碑刻題記》總目録 (*Tangut Epigraphy & Inscriptions*) | 116 | pp. 501–505 |
| 13 | 《英藏黑水城文獻》總目録 (*British Library Stein Collection*) | 4,572 | pp. 507–661 |
| 14 | *Tibetan Texts from Khara-khoto in The Stein Collection of the British Library* | 1,066 | pp. 662–709 |
| 15 | 《英藏及俄藏黑水城漢文文獻整理》總目録 | 381 | pp. 711–725 |
| 16 | 《斯坦因第三次中亞探險所獲甘肅新疆出土漢文文書——未經馬斯伯樂刊布的部分》 | 232 | pp. 726–734 |
| 17 | 《法藏敦煌西夏文文獻》總目録 (*Bibliothèque nationale de France*, Pelliot) | 222 | pp. 736–744 |
| 18 | 《法國吉美國立亞洲藝術博物館藏西夏文獻》總目録 (*Musée Guimet*) | 5 | p. 746 |
| 19 | 《日本藏西夏文文獻》總目録 (*Collections in Japan*) | 196 | pp. 748–755 |
| 20 | 《俄藏黑水城藝術品》總目録 (*Hermitage / Khara-Khoto Artworks*) | 466 | pp. 757–774 |
| 21 | 世界各地散見西夏文獻、西夏文獻拍品總目録 (*Dispersed & Auction Items*) | 125 | pp. 776–793 |

---

## 2. Abbreviations and Bibliography (HMST 2026 Standard)

Formatted in strict accordance with **Dorji Wangchuk, *Hamburg Manual of Style for Tibetology (HMST)*, version of November 3, 2026** (WANGCHUK 2026, §§15–17). A standalone copy and BibTeX file are provided in [`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md) and [`catalogs.bib`](catalogs.bib).

### Abbreviations and Sigla

| Abbr. / Siglum | Resolution |
|---:|---|
| BL | British Library, London |
| BM | British Museum, London (historical shelfmarks for Stein Khara-Khoto manuscripts, now held at BL under `Or. 12380`) |
| EAP | Endangered Archives Programme, British Library (specifically EAP140: *Preservation through digitisation of the Tangut collection at the Institute of Oriental Manuscripts, St. Petersburg*) |
| *HMST* | *Hamburg Manual of Style for Tibetology*. See WANGCHUK 2026 |
| IDP | International Dunhuang Programme (formerly International Dunhuang Project) |
| IOM | Institute of Oriental Manuscripts of the Russian Academy of Sciences (Институт восточных рукописей РАН), St. Petersburg (formerly Leningrad Branch of the Institute of Oriental Studies, ЛО ИНА / ЛО ИВ АН СССР) |
| Inv. No. | Inventory number (`Инв. №`, Инвентарный номер) in the Tangut collection of the IOM, St. Petersburg |
| NLC | National Library of China (中國國家圖書館), Beijing |
| *T* / *Taishō* | *Taishō shinshū daizōkyō* 大正新脩大藏經. See TAKAKUSU & WATANABE 1924–1932 |
| Tang. | Tangut pressmark (`ТАНГ` / `Танг`) in the Tangut collection of the IOM, St. Petersburg |
| Toh. | Tohoku catalog number (*Chibetto daizōkyō sōmokuroku* 西藏大藏經總目錄). See UI *ET AL.* 1934 |
| *TT* | *The Tangut Tripiṭaka*. See GRINSTEAD 1971 |
| *ZCXW* | *Zhongguo cang Xixia wenxian* 中國藏西夏文獻 [Tangut Manuscripts Collected in China] |

### Bibliography (Secondary Sources, Catalogs, and Online Concordances)

| Short Reference | Full Bibliographical Entry |
|---:|---|
| GORBACHEVA & KYČANOV 1963 | Z[oya] I[vanovna] Gorbacheva & E[vgeny] I[vanovich] Kyčanov (comps.), *Tangutskie rukopisi i ksilografy: Spisok otozhdestvlennykh i opredelennykh tangutskikh rukopisei i ksilografov kollektsii Instituta narodov Azii AN SSSR* [Тангутские рукописи и ксилографы: Список отождествленных и определенных тангутских рукописей и ксилографов коллекции Института народов Азии АН СССР]. Moscow: Izdatel’stvo vostochnoi literatury, 1963. |
| GRINSTEAD 1971 | Eric Grinstead (comp.), *The Tangut Tripiṭaka*. 9 vols. Śata-Piṭaka Series 83–91. New Delhi: International Academy of Indian Culture, 1971. |
| HUI & DUAN 2015 | Hong Hui (惠宏) & Yuquan Duan (段玉泉) (eds.), *Xixia wenxian jieti mulu* 西夏文献解题目录 [Annotated Catalog of Tangut Manuscripts]. Yinchuan: Yangguang chubanshe, 2015 [ISBN 978-7-5525-1978-5]. |
| KYČANOV 1999 | Evgeny I[vanovich] Kyčanov (comp.), *Katalog tangutskikh buddiiskikh pamiatnikov Instituta vostokovedeniia Rossiiskoi akademii nauk* [Каталог тангутских буддийских памятников Института востоковедения Российской академии наук], with an introductory essay by Tatsuo Nishida and prepared for publication by Shintarō Arakawa. Kyoto: Kyoto University, 1999. |
| NISHIDA 1977 | Tatsuo Nishida (西田龍雄), *Seikabun Kegonkyō III* 西夏文華嚴經 III [The Hsi-Hsia Avataṃsaka Sūtra, vol. 3]. Kyoto: Kyōto daigaku bungakubu [Faculty of Letters, Kyoto University], 1977 [contains “Seika-yaku butten mokuroku” 西夏譯佛典目錄, pp. 13–59]. |
| TAKAKUSU & WATANABE 1924–1932 | Junjirō Takakusu (高楠順次郎) & Kaigyoku Watanabe (渡邊海旭) (eds.), *Taishō shinshū daizōkyō* 大正新脩大藏經. 85 vols. Tokyo: Taishō issaikyō kankōkai, 1924–1932. |
| UI *ET AL.* 1934 | Hakuju Ui (宇井伯壽), Munetada Suzuki (鈴木宗忠), Yenshō Kanakura (金倉圓照), & Tōkan Tada (多田等觀) (eds.), *Chibetto daizōkyō sōmokuroku* 西藏大藏經總目錄 / *A Complete Catalogue of the Tibetan Buddhist Canons (Bkaḥ-ḥgyur and Bstan-ḥgyur)*. Sendai: Tōhoku Imperial University, 1934. |
| WANGCHUK 2026 | Dorji Wangchuk, *Hamburg Manual of Style for Tibetology (HMST)*, version of November 3, 2026. Hamburg: Universität Hamburg, 2026. |
| WEST 2011–2026a | Andrew West, “Outline of the 1963 Catalogue of Tangut Texts in the IOM.” BabelStone [https://www.babelstone.co.uk/Tangut/1963_Catalog.html, accessed December 29, 2026]. |
| WEST 2011–2026b | *Id.*, “Contents of the Tangut Tripitaka.” BabelStone [https://www.babelstone.co.uk/Tangut/Tangut_Tripitaka.html, accessed December 29, 2026]. |
| WEST 2011–2026c | *Id.*, “Nishida’s Catalogue of Tangut Translations of Buddhist Texts.” BabelStone [https://www.babelstone.co.uk/Tangut/Nishida_Catalog.html, accessed December 29, 2026]. |
| WEST 2011–2026d | *Id.*, “Outline of the 1999 Catalogue of Tangut Buddhist Texts in the IOM.” BabelStone [https://www.babelstone.co.uk/Tangut/1999_Catalog.html, accessed December 29, 2026]. |
| WEST 2011–2026e | *Id.*, “Index of Sanskrit Titles in the 1999 Catalogue of Tangut Buddhist Texts.” BabelStone [https://www.babelstone.co.uk/Tangut/1999_Sanskrit_index.html, accessed December 29, 2026]. |
| WEST 2011–2026f | *Id.*, “Index of Tibetan Titles in the 1999 Catalogue of Tangut Buddhist Texts.” BabelStone [https://www.babelstone.co.uk/Tangut/1999_Tibetan_index.html, accessed December 29, 2026]. |
| WEST 2011–2026g | *Id.*, “List of Images in the 1999 Catalogue of Tangut Buddhist Texts.” BabelStone [https://www.babelstone.co.uk/Tangut/1999_Images.html, accessed December 29, 2026]. |
| WEST 2011–2026h | *Id.*, “Index of Tangut Pressmarks in the IOM.” BabelStone [https://www.babelstone.co.uk/Tangut/IOM_Pressmarks.html, accessed December 29, 2026]. |
| WEST 2011–2026i | *Id.*, “Index of Tangut Inventory Numbers in the IOM.” BabelStone [https://www.babelstone.co.uk/Tangut/IOM_Inv_Nos.html, accessed December 29, 2026]. |
| WEST 2011–2026j | *Id.*, “General Index of Tangut Titles.” BabelStone [https://www.babelstone.co.uk/Tangut/TangutTitles.html, accessed December 29, 2026]. |
| WEST 2011–2026k | *Id.*, “Index of Tangut Texts in the Endangered Archives Project EAP140.” BabelStone [https://www.babelstone.co.uk/Tangut/EAP140.html, accessed December 29, 2026]. |
| ZHANG 2024 | Enfu Zhang (張恩輔) (ed.), *Cunshi Xixia ji Heishuicheng wenxian zongmulu (2024 nianban)* 存世西夏及黑水城文獻總目録（2024 年版） [General Catalog of Extant Tangut and Khara-Khoto Manuscripts, 2024 Edition]. International Khara-Khoto Project, 2024 [online publication: https://www.academia.edu/113250258/%E5%AD%98%E4%B8%96%E8%A5%BF%E5%A4%8F%E5%8F%8A%E9%BB%91%E6%B0%B4%E5%9F%8E%E6%96%87%E7%8D%BB%E7%B8%BD%E7%9B%AE%E9%8C%B22024_%E7%B7%A8%E8%80%85_%E5%BC%B5%E6%81%A9%E8%BC%94_, accessed December 29, 2026]. |

---

## 3. Quick Start

### Python

```python
import gzip, json

# Load manifest & verify counts
manifest = json.load(open("data/manifest.json", encoding="utf-8"))
print(manifest["totalEntries"], "entries across", manifest["totalCatalogSystems"], "catalogs")

# Load any individual catalog (e.g., Nishida 1977)
nishida = json.load(open("data/by_source/nishida1977.json", encoding="utf-8"))
print(nishida[0]["callNumber"], nishida[0]["tangutTitle"], nishida[0]["title"])

# Load full Zhang Enfu 2024 index
with gzip.open("data/tangut_catalog_zhang2024.json.gz", "rt", encoding="utf-8") as f:
    zhang = json.load(f)
print("Zhang 2024 entries:", len(zhang["entries"]))
```

### Rebuilding & Validating

```bash
# Validate all JSON datasets, checksums, counts, and hygiene
python3 scripts/validate_catalog_repo.py

# Re-fetch all 11 live BabelStone catalog pages with lossless rowspan expansion
python3 scripts/fetch_babelstone_catalogs.py --fetch --raw-dir ./tmp_raw --out-dir ./tmp_parsed
```

---

## 4. Copyright, Fair Use, and Scholarly Attribution

This repository distributes **structured bibliographic metadata, shelfmark concordances, normalized indices, and concise fair-use scholarly excerpts** strictly for non-commercial academic reference and cross-catalog discovery. Full monograph prose from copyrighted printed volumes (such as HUI & DUAN 2015, KYČANOV 1999, and NISHIDA 1977) is **not** redistributed verbatim in this public repository; researchers who possess lawful copies of those monographs may run [`scripts/parse_local_catalog_pdfs.py`](scripts/parse_local_catalog_pdfs.py) and [`scripts/build_tangut_unified_catalog.py`](scripts/build_tangut_unified_catalog.py) locally to build an untruncated SQLite index for personal research.

Please cite the underlying primary catalog authors and Andrew West’s BabelStone concordances directly (see Section 2 above and [`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md)) rather than citing this index alone.

---

## 5. AI Usage Disclosure (*HMST* §20)

In accordance with *HMST* §20 (WANGCHUK 2026), the maintainer discloses that AI-assisted tooling was used to draft HTML/PDF parsing scripts, perform automated consistency audits across catalog records, and assist with high-resolution transcription checks of printed catalog pages under human philological supervision. All scholarly citations, shelfmark identifications, and textual readings in academic publications must be independently verified by the researcher against the original printed catalogs and manuscript witnesses.
