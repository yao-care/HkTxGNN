---
layout: default
title: Nitroprusside
parent: 中證據等級 (L3-L4)
nav_order: 626
evidence_level: L4
indication_count: 9
last_modified_at: 2026-11-24
description: "Nitroprusside：預測新適應症為偏頭痛 (Migraine Disorder)（證據等級 L4）。原適應症：香港許可證資料未載明核准適應症"
monitor_inn: "nitroprusside"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "alopecia", "congenital hypotrichosis milia", "diffuse alopecia areata", "hypotrichosis simplex of the scalp", "pulmonary hypertension", "benign prostatic hyperplasia (disease)", "kyphoscoliotic heart disease"]
drugbank_id: DB00325
---

# Nitroprusside
{: .fs-9 }

證據等級: **L4** | 預測適應症: **9** 個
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

## Nitroprusside：從高血壓急症到偏頭痛（預測新適應症）
{: .text-alpha }

## 一句話總結

Nitroprusside（硝普鈉）是一種一氧化氮（NO）供體血管擴張劑，在香港以靜脈注射劑型上市。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效，但目前**沒有臨床試驗**，僅有 **20 篇文獻**，且多為前臨床或機轉研究，並提示 NO 供體反而可能誘發偏頭痛。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未載明核准適應症 |
| 預測新適應症 | 偏頭痛 (Migraine Disorder) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L4 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Nitroprusside 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「硝普鈉（Sodium nitroprusside）與氧合血紅素相互作用，產生變性血紅素、氰化物及一氧化氮（NO）。NO 隨後與血管平滑肌中的鳥苷酸環化酶反應產生 cGMP，cGMP 可降低細胞內鈣濃度，導致血管平滑肌鬆弛，從而使周邊動脈及靜脈擴張。」英文原文："Sodium nitroprusside interacts with oxyhemoglobin to produce methemoglobin, cyanide, and nitric oxide (NO). NO then reacts with guanylate cyclase in vascular smooth muscle to produce cGMP that reduces intracellular calcium concentrations resulting in relaxation of vascular smooth muscle and consequent dilatation of peripheral arteries and veins."（[DailyMed: Nipride Rtu (sodium nitroprusside) prescribing information, EXELA PHARMA SCIENCES, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5acf0836-93ff-4064-b888-3f560e8a558d)，版本日期 2018-07-20；查閱日期 2026-11-19）。根據已知資訊，nitroprusside 是 NO 供體，會活化可溶性鳥苷酸環化酶（soluble guanylate cyclase）並提高 cGMP，使血管平滑肌舒張。

NO 與 CGRP 訊號被認為是偏頭痛病理生理的核心。這是預測的關聯來源，但方向很可能是**促發偏頭痛，而非治療偏頭痛**：NO 供體（如硝酸甘油）已知會在易感者身上誘發偏頭痛發作，nitroprusside 也被用於動物偏頭痛模型作為誘發劑。現有人體研究只比較偏頭痛患者與對照組對 NO、CGRP 的血管反應，並未測試 nitroprusside 作為治療。

因此，高分數較可能反映通路上的關聯，而非治療效益。療效方向（誘發或緩解）尚未釐清，同時也是安全性疑慮。

其他排名較高的預測還包括有先導性證據的肺高壓（L3，文獻涵蓋吸入式 nitroprusside 與靜脈 nitroprusside 用於心臟手術後肺高壓），以及禿髮類疾病、良性前列腺增生等（證據薄弱，建議 Hold）。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

下表列出與偏頭痛最相關的代表性文獻（依證據層級排序，人體研究優先；其餘多為動物或機轉研究）。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [21122149](https://pubmed.ncbi.nlm.nih.gov/21122149/) | 2010 | 橫斷面研究 | BMC Neurology | 評估偏頭痛患者的內皮功能與基礎 NO 釋放 |
| [19528518](https://pubmed.ncbi.nlm.nih.gov/19528518/) | 2009 | 橫斷面研究 | Neurology | 偏頭痛患者存在血管平滑肌細胞功能異常 |
| [18384419](https://pubmed.ncbi.nlm.nih.gov/18384419/) | 2008 | 生理比較 | Cephalalgia | 比較偏頭痛與對照者的 CGRP 與 NO 微循環反應 |
| [16396667](https://pubmed.ncbi.nlm.nih.gov/16396667/) | 2006 | 生理比較 | Cephalalgia | 以 nitroprusside 作為外源 NO 供體，比較偏頭痛患者與對照者前臂血管反應 |
| [39988876](https://pubmed.ncbi.nlm.nih.gov/39988876/) | 2025 | 前臨床（動物） | Cephalalgia | CBD 與 THC 合併可減輕 CGRP、SNP 等誘發的小鼠偏頭痛樣症狀（SNP 為誘發劑） |
| [36697259](https://pubmed.ncbi.nlm.nih.gov/36697259/) | 2023 | 前臨床（動物） | J Neurosci | NO 供體可觸發偏頭痛模型，過氧亞硝酸鹽參與行為反應 |
| [11921057](https://pubmed.ncbi.nlm.nih.gov/11921057/) | 2002 | 機轉研究 | Annals of Neurology | NO 供體（包含 nitroprusside）增加 iNOS 表現，NF-κB 為潛在治療標的 |
| [6745825](https://pubmed.ncbi.nlm.nih.gov/6745825/) | 1984 | 病例報告／回顧 | Fortschr Med | Nitroprusside 用於治療偏頭痛患者服用麥角胺所致的麥角中毒，並非治療偏頭痛本身 |
| [866660](https://pubmed.ncbi.nlm.nih.gov/866660/) | 1977 | 病例報告 | Radiology | 以 nitroprusside 輸注成功治療麥角胺引起的血管痙攣 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-60715 | NITROPRESS INJECTION 25MG/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-66823 | SODIUM NITROPRUSSIDE CONCENTRATE FOR SOLUTION FOR INFUSION 50MG/2ML | 單一成分 | CHEMILL PHARMA LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-nitroprusside-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Nitroprusside 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | sodium nitroprusside | 2 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 1 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-nitroprusside-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共收錄 58 筆交互作用。以下為部分中度（Moderate）交互作用藥物：
  - 類固醇類：hydrocortisone、prednisolone、prednisone、dexamethasone、betamethasone、budesonide、triamcinolone
  - SGLT2 抑制劑：canagliflozin、dapagliflozin、empagliflozin、ertugliflozin
  - 其他：bupropion、morphine、opium、dronabinol、nabilone、promethazine、amifostine、sapropterin

其餘警語與禁忌症請參考原廠仿單。須特別留意：NO 供體可能誘發偏頭痛，且靜脈使用有全身性低血壓風險；本次資料亦指出氰化物中毒風險。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 偏頭痛預測僅有前臨床與人體生理研究支持（L4），無任何臨床試驗；NO 供體為已知偏頭痛誘發劑，療效方向可能相反，高分可能只反映通路關聯。
- 靜脈限定的給藥途徑、低血壓與氰化物毒性風險，使其不適合作為慢性或發作性偏頭痛治療。

**若要推進需要：**
- 釐清作用方向（誘發 vs. 緩解），並評估是否應將此預測重新歸類為「機轉研究工具」而非治療候選。
- 取得香港仿單中的核准適應症、警語與禁忌症資料，以及詳細作用機轉資料。
- 若要探索其他方向，肺高壓（吸入式給藥）為證據相對較多的次要候選（L3），可優先進一步評估。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Nipride Rtu (sodium nitroprusside) prescribing information, EXELA PHARMA SCIENCES, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5acf0836-93ff-4064-b888-3f560e8a558d) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

