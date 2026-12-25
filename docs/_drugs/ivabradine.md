---
layout: default
title: Ivabradine
parent: 僅模型預測 (L5)
nav_order: 493
evidence_level: L5
indication_count: 6
monitor_inn: "IVABRADINE"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-11-24
description: "Ivabradine：預測新適應症為多毛症 (Hypertrichosis)（證據等級 L5）。原適應症：許可證資料中未載明核准適應症"
---

# Ivabradine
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

## Ivabradine：從原適應症資料缺漏到毛髮過多症（hypertrichosis）
{: .text-alpha }

## 一句話總結

Ivabradine 是一種 HCN 通道（If 電流）抑制劑，香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表，但本報告所整理的資料中沒有記載其核准適應症文字。
TxGNN 模型預測它可能對**多毛症 (Hypertrichosis)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測。

<!-- review:begin hk-lic-20261201s-ivabradine-1 -->

> **查核更正（2026-12-01）**：原文為「Ivabradine 是一種 HCN 通道（If 電流）抑制劑，在香港已有 10 張有效許可證，但本報告所整理的資料中沒有記載其核准適應症文字。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-ivabradine-1 -->

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 許可證資料中未載明核准適應症 |
| 預測新適應症 | 多毛症 (Hypertrichosis) |
| TxGNN 預測分數 | 0.9979 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 10 張／共 10 張） |
| 許可證數 | 10 張（有效 10 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ivabradine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Corlanor阻斷負責心臟節律器I f電流的超極化活化環核苷酸門控（HCN）通道，該電流調節心率。在臨床電生理學研究中，心臟作用在竇房（SA）結最為顯著，但亦曾出現AH間期延長及PR間期延長。」英文原文："Corlanor blocks the hyperpolarization-activated cyclic nucleotide-gated (HCN) channel responsible for the cardiac pacemaker I f current, which regulates heart rate. In clinical electrophysiology studies, the cardiac effects were most pronounced in the sinoatrial (SA) node, but prolongation of the AH interval has occurred as has PR interval prolongation."（[DailyMed: Corlanor (ivabradine) prescribing information, Amgen Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92018a65-38f6-45f7-91d4-a34921b81d0d)，版本日期 2026-11-09；查閱日期 2026-11-19）。已知 Ivabradine 為選擇性 HCN 通道（If 電流）抑制劑，作用於竇房結以降低心率。

毛髮過多症與 Ivabradine 的唯一連結，是 TxGNN 模型（深度學習）的計算預測（分數 0.9979）。HCN 通道雖可能在毛囊相關組織表現，但這屬於推測，缺乏資料支持。此分數來自 TxGNN 模型（深度學習），可能反映模型在相關疾病之間學到的相似性，而非生物學證據；高分較可能反映與遺傳性症候群的相似性，而非藥理學上的合理性。因此，這個預測目前**不具備可說明的機轉依據**。

其他排名靠前的預測（皆為 L5、無任何試驗或文獻）：

| 排名 | 預測疾病 | TxGNN 分數 | 說明 |
|------|---------|-----------|------|
| 2 | Ambras 型先天性全身性多毛症 | 0.9972 | 與 TRPS1 調控異常相關，與 HCN 抑制無已知關聯 |
| 3 | 伴有牙齒／牙周異常的畸形症候群 | 0.9972 | 類別過於異質，無法作為單一標的評估 |
| 4 | 以 Dandy-Walker 畸形為主要特徵的症候群 | 0.9970 | 結構性先天缺陷，降心率機轉不預期能矯正 |
| 5 | 孤立性遺傳性毛幹異常 | 0.9969 | 多為結構或角蛋白缺陷，無 HCN 關聯 |
| 6 | 腎因性抗利尿激素不當分泌症候群 | 0.9908 | 與 AVPR2 活化突變相關，Ivabradine 不作用於此路徑 |

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-ivabradine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ivabradine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT07135258](https://clinicaltrials.gov/study/NCT07135258) | Atrial Fibrillation: In Search for the Optimal Target for Rate Control | Phase 4 | Not Yet Recruiting | 200 | Queen Mary Hospital | 2025-10-01 – 2027-10-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ivabradine-1 -->

## 香港上市資訊

香港含本藥成分的許可證均為單一成分製劑（張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表）。資料中未載明劑型與核准適應症文字。

<!-- review:begin hk-lic-20261201s-ivabradine-2 -->

> **查核更正（2026-12-01）**：原文為「下列 10 張許可證均為單一成分製劑、狀態有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-ivabradine-2 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-55438 | CORALAN TAB 7.5MG | 單一成分 | SERVIER HONG KONG LIMITED | 有效 |
| HK-55439 | CORALAN TAB 5MG | 單一成分 | SERVIER HONG KONG LIMITED | 有效 |
| HK-68232 | IVACORD 5 TABLETS 5MG | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |
| HK-68233 | IVACORD 7.5 TABLETS 7.5MG | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |
| HK-68712 | IVABRADINE TABLETS 5MG | 單一成分 | CHEMILL PHARMA LIMITED | 有效 |

上表列出其中 5 張（共 10 張）。

<!-- licenses:end -->

另有 5 張許可證（HK-68713、HK-68765、HK-68766、HK-68861、HK-68862），分別由 Chemill Pharma、SB Pharma 與 Sandoz Hong Kong 持有，此處僅列出前 5 張主要許可證。

<!-- review:begin hk-lf-20261225-ivabradine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ivabradine 在資料中有 10 項註冊，其中 10 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ivabradine (as hydrochloride) | 8 |
| 有效成分組合（註冊名單原文） | ivabradine (as oxalate) | 2 |
| 註冊證持有商 | SB PHARMA LIMITED | 2 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 2 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 2 |
| 註冊證持有商 | SERVIER HONG KONG LIMITED | 2 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 2 |
| 製劑類別 | 單一成分 | 10 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 10 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ivabradine-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共記錄 100 筆交互作用，以下為部分範例。
  - **嚴重 (Major)**：Aprepitant、Clarithromycin、Dolasetron、Palonosetron、Cisapride、Clotrimazole、Granisetron、Levofloxacin、Ondansetron、Papaverine、Cobicistat
  - **中度 (Moderate)**：Famotidine、Ranitidine、Dexamethasone、Cimetidine、Metreleptin、Miconazole、Nizatidine、Troglitazone

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型計算，沒有任何臨床試驗或文獻直接研究 Ivabradine 用於多毛症，證據等級為 L5。
- 作用機轉（降低心率的 HCN 抑制）與多毛症缺乏可辨識的生物學關聯，且六個預測疾病多為罕見遺傳或先天性疾病，不易進行臨床研究。

**若要推進需要：**
- 補齊香港許可證的核准適應症與仿單警語、禁忌症
- 取得詳細的作用機轉資料，並以實驗或文獻檢驗 HCN 通道與毛囊生物學的關聯
- 進行前臨床研究（如毛囊模型），再評估是否有進一步開發的價值

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Corlanor (ivabradine) prescribing information, Amgen Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92018a65-38f6-45f7-91d4-a34921b81d0d) |
| 2026-12-01 | 「已有 10 張有效許可證」→ 指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「下列 10 張均單一成分、有效」→「均為單一成分」＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 10 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

