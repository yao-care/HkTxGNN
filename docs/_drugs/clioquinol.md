---
layout: default
title: Clioquinol
parent: 僅模型預測 (L5)
nav_order: 210
evidence_level: L5
indication_count: 2
monitor_inn: "CLIOQUINOL"
predicted_indications: ["ectothrix infectious disease", "endothrix infectious disease"]
last_modified_at: 2026-11-24
description: "Clioquinol：預測新適應症為毛外型感染性疾病 (Ectothrix Infectious Disease)（證據等級 L5）。原適應症：足癬、體癬、癬菌感染、鼠蹊與肛周皮膚黴菌病"
---

# Clioquinol
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Clioquinol：從皮膚黴菌感染到毛外型癬菌感染 (Ectothrix Infectious Disease)
{: .text-alpha }

## 一句話總結

Clioquinol 是外用抗真菌／抗菌藥物，在 TxGNN 知識圖譜中記錄的使用方向為足癬、體癬等皮膚黴菌感染。
TxGNN 模型預測它可能對**毛外型感染性疾病 (Ectothrix Infectious Disease)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症（知識圖譜記錄） | 足癬、體癬、癬菌感染、鼠蹊與肛周皮膚黴菌病（此為知識圖譜中的關聯，非香港許可證文字所載） |
| 預測新適應症 | 毛外型感染性疾病 (Ectothrix Infectious Disease) |
| TxGNN 預測分數 | 0.9926 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 53 張／共 53 張） |
| 許可證數 | 53 張（有效 53 張） |
| 建議決策 | Hold |

另有第二個預測：**毛內型感染性疾病 (Endothrix Infectious Disease)**，分數 0.9919，同樣為 L5、建議 Hold，詳見下文。

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Clioquinol 作用機轉（非官方翻譯）：「鋅螯合劑；銅螯合劑；鐵螯合劑」。英文原文："Zinc chelating agent; Copper chelating agent; Iron chelating agent"（[ChEMBL CHEMBL497 (clioquinol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL497)，CC BY-SA 3.0；查閱日期 2026-11-19）。一般認為 clioquinol 的抗真菌活性與銅、鋅、鐵等金屬離子螯合有關，可能干擾真菌的金屬酶；但這屬於一般性推論，並非本次資料所確認的機轉。

毛外型感染是皮癬菌感染，真菌孢子形成於毛幹外側，主要由小孢子菌屬 (*Microsporum*) 及部分毛癬菌屬 (*Trichophyton*) 引起。此預測分數來自 TxGNN 模型（深度學習），可能反映模型在相關疾病之間學到的相似性，並非生物學證據。

但有明顯限制：毛髮毛幹感染的外用藥物毛囊滲透性差，標準治療通常需要全身性抗真菌藥，從體表癬外推到毛幹感染並不直接。

**第二個預測（毛內型感染）：** 真菌生長在毛幹內部，主要為斷髮毛癬菌 (*T. tonsurans*) 與紫色毛癬菌 (*T. violaceum*)。推論與上述相同，但毛幹內寄生使外用藥物遞送更加困難，標準治療亦為全身性抗真菌治療。Clioquinol 全身暴露有已知神經毒性風險（如亞急性脊髓視神經病變 SMON），在缺乏新資料前不宜考慮全身途徑。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

以下為其中部分（含本藥成分的許可證皆為複方；張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表）。資料中未提供核准適應症與劑型文字。

<!-- review:begin hk-lic-20261117-clioquinol-1 -->

> **查核更正（2026-11-24）**：原文為「以下為已列出的 20 張許可證中的 5 張（總數至少 20 張，清單可能不完整）。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-clioquinol-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64376 | EURO-HYDROFORM CREAM | 複方 | EUROPHARM LAB CO LTD | 有效 |
| HK-21173 | HYDROCORTISONE WITH CLIOQUINOL CREAM | 複方 | VICKMANS LABORATORIES LTD | 有效 |
| HK-53961 | TOPICAN CREAM | 複方 | EUROPHARM LAB CO LTD | 有效 |
| HK-36901 | QUINOSONE CREAM | 複方 | ADVANCE PHARMACEUTICAL COMPANY LIMITED | 有效 |
| HK-28056 | SUPRAL CREAM | 複方 | VICKMANS LABORATORIES LTD | 有效 |

上表列出其中 5 張（共 53 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-clioquinol-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Clioquinol 在資料中有 53 項註冊，其中 53 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | betamethasone valerate; clioquinol; gentamicin sulfate; tolnaftate | 20 |
| 有效成分組合（註冊名單原文） | betamethasone valerate; clioquinol; clotrimazole; gentamicin sulfate | 10 |
| 有效成分組合（註冊名單原文） | betamethasone (as valerate); clioquinol; gentamicin (as sulfate); tolnaftate | 7 |
| 有效成分組合（註冊名單原文） | betamethasone valerate; clioquinol; neomycin sulfate; tolnaftate | 6 |
| 有效成分組合（註冊名單原文） | betamethasone (as dipropionate); clioquinol; diphenhydramine hydrochloride; miconazole nitrate; neomycin sulfate; tolnaftate | 5 |
| 有效成分組合（註冊名單原文） | clioquinol; hydrocortisone acetate | 2 |
| 有效成分組合（註冊名單原文） | 其餘 2 項 | 3 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 15 |
| 註冊證持有商 | ADVANCE PHARMACEUTICAL COMPANY LIMITED | 10 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 9 |
| 註冊證持有商 | LOYAL ADVANCE LIMITED | 6 |
| 註冊證持有商 | MEYER PHARMACEUTICALS LTD | 6 |
| 註冊證持有商 | 其餘 6 項 | 7 |
| 製劑類別 | 複方 | 53 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 53 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-clioquinol-1 -->

## 細胞毒性

本藥非抗腫瘤藥物，不適用。

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單文字）：腎上腺皮質功能不全、艾迪生氏病、皮膚萎縮、微血管擴張、微血管疾病、遺傳性出血性微血管擴張症、周邊血管疾病、間歇性跛行、周邊動脈疾病。
- 其他安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 兩個預測皆僅有模型分數支持，沒有直接研究，證據等級為 L5。
- 毛幹內外的感染外用藥物滲透有限，標準治療為全身治療，而 clioquinol 的全身使用有神經毒性疑慮。

**若要推進需要：**
- 補齊 clioquinol 的作用機轉資料，並取得香港仿單的警語與禁忌資訊。
- 進行文獻與試驗檢索，確認是否有針對頭癬（毛外型／毛內型）的直接研究。
- 體外藥敏試驗（對 *Microsporum*、*T. tonsurans* 等菌株）與毛囊／毛幹遞送可行性評估。
- 釐清給藥途徑是否可行（外用 vs 全身），並進行風險效益評估。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「以下為已列出的 20 張許可證中的 5 張（總數至少 20 張，清單可能不完整）」→「以下為其中部分（含本藥成分的許可證皆為複方；張數與有效張數見」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL497 (clioquinol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL497) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 53 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

