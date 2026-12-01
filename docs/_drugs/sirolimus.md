---
layout: default
title: Sirolimus
parent: 僅模型預測 (L5)
nav_order: 817
evidence_level: L5
indication_count: 6
monitor_inn: "SIROLIMUS"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "uterine corpus perivascular epithelioid cell tumor", "benign PEComa", "lung PEComa", "vulva sarcoma"]
last_modified_at: 2026-11-24
description: "Sirolimus：預測新適應症為脂肪肉瘤 (liposarcoma)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Sirolimus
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

## Sirolimus: 脂肪肉瘤 (liposarcoma)
{: .text-alpha }

## 一句話總結

Sirolimus 是一種 mTOR 抑制劑，目前在香港有單一成分製劑上市。
TxGNN 模型預測它可能對**脂肪肉瘤 (liposarcoma)** 有效，
但目前僅有 **1 個已完成但未公布結果的 Phase 2 單臂試驗**，且尚無已發表研究直接驗證 sirolimus 對脂肪肉瘤的療效，因此證據等級為 L5。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 脂肪肉瘤 (liposarcoma) |
| TxGNN 預測分數 | 0.9989 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Sirolimus 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「FYARRO 中的 sirolimus 為雷帕黴素機制標靶激酶（mTOR，舊稱哺乳動物雷帕黴素標靶）抑制劑。mTOR 是一種絲胺酸蘇胺酸激酶，位於 PI3K/AKT 路徑下游，控制細胞存活、生長及增生等關鍵細胞過程，且常在多種人類癌症中失調。在細胞內，sirolimus 會與親免素 FK 結合蛋白-12（FKBP-12）結合，形成免疫抑制複合物。」英文原文："Sirolimus in FYARRO is an inhibitor of mechanistic target of rapamycin kinase (mTOR, previously known as mammalian target of rapamycin). mTOR, a serine threonine kinase, is downstream of the PI3K/AKT pathway, controls key cellular processes such as cell survival, growth, and proliferation, and is commonly dysregulated in several human cancers. In cells, sirolimus binds to the immunophilin, FK Binding Protein-12 (FKBP-12), to generate an immunosuppressive complex."（[DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf)，版本日期 2026-09-09；查閱日期 2026-11-19）。根據已知資訊，sirolimus 屬於 mTOR 抑制劑，可抑制 mTORC1。

軟組織肉瘤（包括脂肪肉瘤）已有 mTOR 路徑活化的報告，因此在機轉上，抑制 mTORC1 可能有助於減緩腫瘤生長。這是此預測在生物學上的主要依據。

不過，目前唯一相關的試驗是 sirolimus 與 cyclophosphamide 併用的單臂試驗，無法單獨釐清 sirolimus 的貢獻；其他文獻多為綜述或與器官移植後癌症風險相關的間接研究。整體而言，這仍是待驗證的研究假說。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02821507](https://clinicaltrials.gov/study/NCT02821507) | Phase 2 | 完成 | 70 | sirolimus 併用 cyclophosphamide，用於轉移性或無法切除的黏液樣脂肪肉瘤與軟骨肉瘤；單臂設計，目前無公布結果 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [16434506](https://pubmed.ncbi.nlm.nih.gov/16434506/) | 2006 | RCT | J Am Soc Nephrol | 腎移植後改用 sirolimus 可降低癌症風險（非脂肪肉瘤研究） |
| [39796641](https://pubmed.ncbi.nlm.nih.gov/39796641/) | 2024 | Review | Cancers | 軟組織肉瘤新興治療進展 |
| [37222206](https://pubmed.ncbi.nlm.nih.gov/37222206/) | 2023 | Review | Curr Opin Oncol | 晚期肉瘤標靶藥物臨床試驗回顧 |
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Review | Bull Cancer | 罕見結締組織腫瘤與肉瘤的標靶治療 |
| [26093731](https://pubmed.ncbi.nlm.nih.gov/26093731/) | 2015 | Cohort | Transplant Proc | 腎移植長期免疫抑制患者的癌症篩檢 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-50220 | RAPAMUNE TAB 1MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-67922 | RAPAMUNE ORAL SOLUTION 1MG/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-61049 | RAPAMUNE TAB 0.5MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

- **藥物交互作用**（共查得 100 筆，以下列出部分主要者）：
  - 重度：Amphotericin B、Amphotericin B（脂質複合物）、Mesalazine、Balsalazide、Clarithromycin
  - 中度：Acarbose、Hydrocortisone、Metformin、Pioglitazone、Dexamethasone、Cimetidine、Aprepitant 等

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
目前沒有已發表的研究直接驗證 sirolimus 對脂肪肉瘤的療效，唯一相關試驗為未公布結果的單臂併用試驗，無法分離 sirolimus 的單獨貢獻，因此證據等級僅為 L5，屬於研究假說階段。

**若要推進需要：**
- 取得 NCT02821507 的結果或相關發表資料，評估療效與安全性
- 設計 sirolimus 用於脂肪肉瘤的對照試驗或進行更完整的文獻回顧
- 補充詳細的作用機轉資料
- 取得原廠仿單的警語、禁忌症與適應症資訊，並評估免疫抑制、感染及藥物交互作用的風險管理

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

