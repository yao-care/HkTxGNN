---
layout: default
title: Alfentanil
parent: 僅模型預測 (L5)
nav_order: 34
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Alfentanil：預測新適應症為腎因性抗利尿不當症候群 (NSIAD)（證據等級 L5）。原適應症：資料未載明"
monitor_inn: "ALFENTANIL"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Alfentanil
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

## Alfentanil：從（原適應症未載明）到腎因性抗利尿不適當症候群
{: .text-alpha }

## 一句話總結

Alfentanil 是一種 mu 類鴉片受體促效劑，在香港已有上市許可證，但目前資料未載明其核准適應症。
TxGNN 模型預測它可能對**腎因性抗利尿不當症候群 (Nephrogenic Syndrome of Inappropriate Antidiuresis, NSIAD)** 有效，
但目前**沒有任何臨床試驗或文獻**支持，僅有模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明 |
| 預測新適應症 | 腎因性抗利尿不當症候群 (NSIAD) |
| TxGNN 預測分數 | 0.9951 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Alfentanil 作用機轉（非官方翻譯）：「μ 類鴉片受體促效劑」。英文原文："Mu opioid receptor agonist"（[ChEMBL CHEMBL1200531 (alfentanil hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200531)，CC BY-SA 3.0；查閱日期 2026-12-01）。Alfentanil 屬於鴉片類止痛藥，一般認為是作用於 mu 類鴉片受體。

NSIAD 是由抗利尿激素第二型受體（AVPR2）的活化型突變所引起。受體在沒有血管加壓素的情況下持續活化，導致水分滯留與低血鈉。鴉片類藥物可影響血管加壓素的釋放，也可能經由中樞作用造成類似 SIADH 的抗利尿效果。

不過，NSIAD 的問題出在血管加壓素分泌下游的受體本身，鴉片類藥物理論上無法矯正這種異常，反而可能加重水分滯留與低血鈉。這個預測的分數來自 TxGNN 模型（深度學習），較可能反映模型從相關疾病之間學到的相似性（例如與血管加壓素或水分平衡路徑的間接關聯），而不是生物學證據，也不代表具生物學合理性的治療機轉。作用機轉已連同出處引用於上文（[ChEMBL](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200531)）。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-23819 | RAPIFEN INJ 0.5MG/ML | 單一成分 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 有效 |

<!-- licenses:end -->

製造商：DCH Auriga (Hong Kong) Limited – Healthcare Division

---

<!-- review:begin hk-lf-20261225-alfentanil-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Alfentanil 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | alfentanil (as hydrochloride) | 1 |
| 註冊證持有商 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-alfentanil-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自 TxGNN 知識圖譜的藥物－疾病禁忌關聯，並非仿單內容）：腎臟疾病、輸尿管積膿、肝臟疾病、膽囊疾病、低血壓疾患、假性腦瘤、顱內高壓。
- **藥物交互作用**：共查詢到 100 筆，以下為部分主要項目。
  - **嚴重 (Major)**：Aprepitant、Bupropion、Clarithromycin、Clotrimazole、Dexfenfluramine、Dolasetron、Fenfluramine、Granisetron、Lorcaserin
  - **中度 (Moderate)**：Atropine、Cimetidine、Clidinium、Dexamethasone、Dicyclomine、Dronabinol、Eluxadoline、Glycopyrronium、Hyoscyamine、Mazindol

仿單的警語與禁忌資料尚未取得，其餘安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測只有模型分數支持，沒有臨床試驗或文獻佐證（證據等級 L5）。
- 機轉上，鴉片類藥物不太可能矯正受體持續活化所致的 NSIAD，反而可能惡化低血鈉，且該藥的知識圖譜禁忌包含腎臟疾病。

**若要推進需要：**
- 取得完整的作用機轉資料（MOA），並重新評估與 AVPR2 路徑的機轉關聯
- 取得香港仿單的警語、禁忌與核准適應症
- 進行系統性文獻與臨床試驗檢索，確認是否有任何支持或反對的證據
- 在釐清生物學合理性之前，不建議投入進一步開發資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200531 (alfentanil hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200531) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200531 (alfentanil hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200531) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

