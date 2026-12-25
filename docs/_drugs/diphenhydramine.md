---
layout: default
title: Diphenhydramine
parent: 僅模型預測 (L5)
nav_order: 283
drugbank_id: DB01075
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "DIPHENHYDRAMINE"
predicted_indications: ["rosacea conjunctivitis"]
description: "Diphenhydramine：預測新適應症為酒糟性結膜炎 (rosacea conjunctivitis)（證據等級 L5）。香港藥劑製品註冊：281 張（有效 277 張）"
---

# Diphenhydramine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Diphenhydramine: 酒糟性結膜炎 (rosacea conjunctivitis)
{: .text-alpha }

## 一句話總結

Diphenhydramine 是第一代 H1 組織胺受體拮抗劑，原本用於過敏性鼻炎、血管運動性鼻炎、各類過敏性結膜炎及失眠。
TxGNN 模型預測它可能對**酒糟性結膜炎 (Rosacea Conjunctivitis)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 酒糟性結膜炎 (rosacea conjunctivitis) |
| TxGNN 預測分數 | 0.9920 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 277 張／共 281 張） |
| 許可證數 | 281 張（有效 277 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Diphenhydramine 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Diphenhydramine hydrochloride 是一種具有抗膽鹼（乾燥）及鎮靜副作用的抗組織胺藥。抗組織胺藥似乎是與組織胺競爭效應細胞上的細胞受體位點。注射劑型的 diphenhydramine hydrochloride 起效迅速。」英文原文："Diphenhydramine hydrochloride is an antihistamine with anticholinergic (drying) and sedative side effects. Antihistamines appear to compete with histamine for cell receptor sites on effector cells. Diphenhydramine hydrochloride in the injectable form has a rapid onset of action."（[DailyMed: diphenhydramine hydrochloride prescribing information, Henry Schein, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af972e71-62ab-40c6-925a-cbcb4d6720a4)，版本日期 2026-10-28；查閱日期 2026-11-19）。根據已知藥理知識，diphenhydramine 是第一代 H1 受體拮抗劑，可阻斷組織胺引起的眼部搔癢、紅腫與充血，因此在過敏性結膜炎中有明確用途。這是它與預測新適應症之間唯一較合理的連結。

不過，酒糟性（眼部酒糟）結膜炎的成因主要是瞼板腺功能異常、淚膜不穩定、蠕形蟎（Demodex）定植，以及先天免疫活化、基質金屬蛋白酶與 IL-1、TNF-α 等發炎路徑，組織胺最多只扮演次要角色。因此 0.992 的高分較可能反映的是模型中與已核准結膜炎適應症的網絡接近性，而非針對此疾病的特異生物學依據。

另外，第一代抗組織胺的抗膽鹼作用可能加重乾眼，而乾眼正是眼部酒糟的常見問題，這點需要特別留意。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出部分主要許可證，其核准適應症文字在資料中皆未載明：

<!-- review:begin hk-lic-20261117-diphenhydramine-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效的單一成分許可證（無已註銷者），以下列出 5 張主要許可證，其核准適應症文字在資料中皆未載明：」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-diphenhydramine-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66947 | JOYISH DIPHENHYDRAMINE HYDROCHLORIDE CAPSULES 25MG | 單一成分 | WELLDONE PHARMACEUTICALS LIMITED | 有效 |
| HK-13049 | NA-DRAMINE SYRUP 20MG/5ML | 單一成分 | NATIONAL PHARMACEUTICAL CO LTD | 有效 |
| HK-67555 | DIPHENHYDRAMINE HYDROCHLORIDE INJECTION USP 50MG/1ML | 單一成分 | SINO-ASIA PHARMACEUTICAL SUPPLIES LTD | 有效 |
| HK-36413 | ANTICIN CREAM 2% | 單一成分 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 有效 |
| HK-46402 | DIPHENHYDRAMINE ORAL SOLN 0.2% | 單一成分 | MEDIPHARMA LTD | 有效 |

上表列出其中 5 張（共 281 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-diphenhydramine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Diphenhydramine 在資料中有 281 項註冊，其中 277 項仍在現行名單，4 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | clobetasol propionate; clotrimazole; diphenhydramine hydrochloride; neomycin sulfate | 82 |
| 有效成分組合（註冊名單原文） | clobetasol propionate; diphenhydramine hydrochloride; miconazole nitrate; neomycin sulfate | 22 |
| 有效成分組合（註冊名單原文） | diphenhydramine hydrochloride | 21 |
| 有效成分組合（註冊名單原文） | diphenhydramine hydrochloride; miconazole nitrate; neomycin sulfate; triamcinolone acetonide | 20 |
| 有效成分組合（註冊名單原文） | clobetasol propionate; clotrimazole; diphenhydramine hydrochloride; gentamicin sulfate | 18 |
| 有效成分組合（註冊名單原文） | diphenhydramine hydrochloride; neomycin sulfate; sulfadiazine; triamcinolone acetonide | 15 |
| 有效成分組合（註冊名單原文） | 其餘 40 項 | 99 |
| 註冊證持有商 | MARCHING PHARMACEUTICAL LIMITED | 61 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 48 |
| 註冊證持有商 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 42 |
| 註冊證持有商 | MEYER PHARMACEUTICALS LTD | 29 |
| 註冊證持有商 | ADVANCE PHARMACEUTICAL COMPANY LIMITED | 15 |
| 註冊證持有商 | 其餘 29 項 | 82 |
| 製劑類別 | 複方 | 256 |
| 製劑類別 | 單一成分 | 21 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 277 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-diphenhydramine-1 -->

## 安全性考量

- **藥物交互作用**：本次資料查詢共找到 100 筆交互作用紀錄（以下為已列出的 20 筆中的主要項目）。
  - **嚴重 (Major)**：Potassium citrate、Eliglustat
  - **中度 (Moderate)**：多為抗膽鹼類藥物（如 Atropine、Hyoscyamine、Glycopyrronium、Dicyclomine）、鴉片類（如 Morphine）及其他中樞神經抑制相關藥物（如 Bupropion、Dronabinol、Nabilone、Metoclopramide、Loperamide）
- **與新適應症相關的考量**：第一代抗組織胺的抗膽鹼效應可能加重乾眼，需在眼部酒糟族群中特別評估。

其餘警語與禁忌症資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前僅有 TxGNN 模型預測（L5），沒有臨床試驗與文獻佐證。
- 酒糟性結膜炎的主要病理機轉與組織胺關聯有限，且抗膽鹼效應可能加重乾眼，風險效益並不明確。

**若要推進需要：**
- 取得香港衛生署仿單，確認警語、禁忌症與核准適應症（目前安全性資料有缺口）。
- 補充詳細的作用機轉資料（MOA）。
- 進行文獻與臨床試驗的系統性檢索，確認有無眼部酒糟使用抗組織胺的先導證據。
- 評估眼用劑型的可行性（目前路徑相容性尚未評估）。
- 設計針對乾眼惡化風險的安全性評估。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效的單一成分許可證（無已註銷者），以下列出 5 張主要許可證」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: diphenhydramine hydrochloride prescribing information, Henry Schein, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af972e71-62ab-40c6-925a-cbcb4d6720a4) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 277 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

