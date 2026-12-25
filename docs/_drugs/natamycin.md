---
layout: default
title: Natamycin
parent: 僅模型預測 (L5)
nav_order: 610
evidence_level: L5
indication_count: 6
monitor_inn: "NATAMYCIN"
predicted_indications: ["vulvitis", "trichomonal vulvovaginitis", "postmenopausal atrophic vaginitis", "ulceration of vulva", "vulvar neoplasm", "tinea nigra"]
last_modified_at: 2026-11-24
description: "Natamycin：預測新適應症為外陰炎 (vulvitis)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Natamycin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
{: .fs-6 .fw-300 }

---

## 目錄
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## 藥師評估報告

</div>

## Natamycin: 外陰炎 (vulvitis)
{: .text-alpha }

## 一句話總結

Natamycin 是一種抗真菌藥，在香港以眼用懸浮液劑型上市。
TxGNN 模型預測它可能對**外陰炎 (vulvitis)** 有效，但目前沒有任何研究直接以外陰炎為對象。
現有資料包括 1 個間接相關的 Phase 3 試驗和數篇陰道用 natamycin 的文獻。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 外陰炎 (vulvitis) |
| TxGNN 預測分數 | 0.9981 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Natamycin 作用機轉（非官方翻譯）：「Ergosterol螯合劑」。英文原文："Ergosterol sequestering agent"（[ChEMBL CHEMBL1200656 (natamycin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200656)，CC BY-SA 3.0；查閱日期 2026-11-19）。Natamycin 屬多烯類抗真菌藥，一般認為是透過結合真菌細胞膜上的麥角固醇（ergosterol）發揮作用。

如果外陰炎是真菌感染引起的，這個抗真菌機轉在理論上適用。但這個推論只適用於感染性外陰炎，不適用於其他原因（例如荷爾蒙變化、過敏或刺激）所致的外陰炎。目前找到的臨床研究，也不是以外陰炎作為獨立終點來設計。

此外，本地許可證的劑型是眼用懸浮液，與外陰或陰道局部使用的劑型不同。若要朝這個方向推進，必須另外評估劑型與給藥途徑。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT06411314](https://clinicaltrials.gov/study/NCT06411314) | Phase 3 | 完成 | 218 | 比較 Natamycin 100 mg + Lactulose 300 mg 陰道栓劑、Pimafucin（Natamycin 100 mg）與單用 Lactulose 的優效性及安全性，對象為非懷孕成年女性。針對的是外陰陰道的真菌感染，並非以外陰炎為獨立主要終點，屬間接證據 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39979898](https://pubmed.ncbi.nlm.nih.gov/39979898/) | 2025 | RCT | BMC Women's Health | Natamycin + Lactulose 陰道栓劑在成年女性中的療效與安全性，為上述 Phase 3 試驗的發表 |
| [4561566](https://pubmed.ncbi.nlm.nih.gov/4561566/) | 1972 | RCT | Med J Aust | 比較 amphotericin B 與 natamycin（Pimafucin）陰道塞劑的療效 |
| [6760652](https://pubmed.ncbi.nlm.nih.gov/6760652/) | 1982 | 臨床研究 | Acta Obstet Gynecol Scand | 33 位患者使用 natamycin 陰道錠 10 天，伴侶同時治療者治癒率 94%，伴侶使用安慰劑者 88%，兩者無顯著差異 |
| [6966774](https://pubmed.ncbi.nlm.nih.gov/6966774/) | 1980 | 臨床研究 | N Z Med J | 50 位女性使用 natamycin 陰道錠 10 天，兩週治癒率 76%，四週時維持 |
| [1082689](https://pubmed.ncbi.nlm.nih.gov/1082689/) | 1975 | 臨床研究 | Zentralbl Gynakol | 口服 metronidazole 加陰道 natamycin 錠劑，用於泌尿生殖道混合感染 |
| [18288724](https://pubmed.ncbi.nlm.nih.gov/18288724/) | 2008 | 製劑研究 | J Pharm Sci | Natamycin 與 γ-環糊精包合物的陰道黏膜黏附製劑，可提升溶解度與穩定性，抗黴活性不減 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-41714 | NATACYN OPHTHALMIC SUSPENSION 5% | 單一成分 | LINK HEALTHCARE HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-natamycin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Natamycin 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | natamycin | 1 |
| 註冊證持有商 | LINK HEALTHCARE HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-natamycin-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
沒有任何已引用的試驗或文獻直接以外陰炎為研究對象，因此證據等級只能定為 L5。現有的 Phase 3 試驗和文獻只是間接支持。本地許可證的劑型為眼用，與外陰局部使用不同，所以目前不建議推進。

**若要推進需要：**
- 以外陰炎（需區分感染性與非感染性）為明確族群與終點的臨床研究
- 外陰或陰道局部劑型與給藥途徑的可行性評估
- 取得原廠仿單中的警語、禁忌與作用機轉資料
- 確認感染性外陰炎中真菌病因所占的比例，以界定適用族群

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1200656 (natamycin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200656) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

