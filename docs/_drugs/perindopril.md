---
layout: default
title: Perindopril
parent: 僅模型預測 (L5)
nav_order: 684
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-01
monitor_inn: "perindopril"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
description: "Perindopril：預測新適應症為惡性高血壓腎病變 (malignant hypertensive renal disease)（證據等級 L5）。香港藥劑製品註冊：16 張（有效 16 張）"
---

# Perindopril
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Perindopril: 惡性高血壓腎病變 (malignant hypertensive renal disease)
{: .text-alpha }

## 一句話總結

Perindopril 是一種血管收縮素轉換酶（ACE）抑制劑，原本用於治療高血壓。
TxGNN 模型預測它可能對**惡性高血壓腎病變 (Malignant Hypertensive Renal Disease)** 有效，
但目前**沒有臨床試驗**，僅有 **1 篇間接相關文獻**，證據以模型預測為主。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 惡性高血壓腎病變 (malignant hypertensive renal disease) |
| TxGNN 預測分數 | 0.9977 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 16 張／共 16 張） |
| 許可證數 | 16 張（有效 16 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Perindopril 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Perindopril erbumine 是 perindoprilat 的前驅藥，perindoprilat 可抑制人類受試者及動物體內的 ACE。一般認為 perindoprilat 降低血壓的機轉主要是抑制 ACE 活性。」英文原文："Perindopril erbumine is a pro-drug for perindoprilat, which inhibits ACE in human subjects and animals. The mechanism through which perindoprilat lowers blood pressure is believed to be primarily inhibition of ACE activity."（[DailyMed: perindopril erbumine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef)，版本日期 2024-03-13；查閱日期 2026-12-01）。根據已知資訊，perindopril 屬於 ACE 抑制劑類別，其降血壓療效在高血壓中已被證實。ACE 抑制劑透過阻斷腎素-血管收縮素-醛固酮系統（RAAS）降低血壓，並可降低腎絲球內壓力。

惡性高血壓腎病變是嚴重高血壓造成的腎臟損傷，與原適應症（高血壓）關係密切。從機轉上，阻斷 RAAS 對高血壓相關腎損傷有合理性。

不過，目前沒有針對惡性高血壓腎病的專屬臨床證據。0.9977 的 TxGNN 模型（深度學習）分數只是計算預測，不等於臨床療效。唯一的文獻是腎癌切除後單側腎功能的研究，與本適應症僅間接相關。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下僅列出與預測適應症有一定關聯者。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [36382821](https://pubmed.ncbi.nlm.nih.gov/36382821/) | 2022 | 觀察性研究（依標題推斷） | Urologiia | 腎癌腎切除術後單側腎臟的功能狀態；與本適應症僅間接相關 |

## 香港上市資訊

含本藥成分的許可證張數與狀態見本頁快速總覽與下表。以下列出部分主要許可證，其劑型與核准適應症文字在資料中皆未載明。

<!-- review:begin hk-lic-20261201s-perindopril-1 -->

> **查核更正（2026-12-01）**：原文為「香港共有 16 張有效許可證，皆為單一許可證類別。以下列出 5 張主要許可證，」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-perindopril-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64135 | SYN-PERINDOPRIL TABLETS 2MG | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |
| HK-57450 | ACERTIL AR TAB 5MG | 單一成分 | SERVIER HONG KONG LIMITED | 有效 |
| HK-59753 | PERINDAL TAB 2MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-59826 | COVINACE TAB 4MG | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |
| HK-53853 | PROVINACE TAB 4MG | 單一成分 | FP HEALTHCARE LIMITED | 有效 |

上表列出其中 5 張（共 16 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-perindopril-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Perindopril 在資料中有 16 項註冊，其中 16 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | perindopril erbumine | 7 |
| 有效成分組合（註冊名單原文） | amlodipine (as besilate); perindopril arginine | 3 |
| 有效成分組合（註冊名單原文） | indapamide; perindopril arginine | 2 |
| 有效成分組合（註冊名單原文） | amlodipine (as besilate); indapamide; perindopril arginine | 2 |
| 有效成分組合（註冊名單原文） | perindopril arginine | 1 |
| 有效成分組合（註冊名單原文） | indapamide; perindopril erbumine | 1 |
| 註冊證持有商 | SERVIER HONG KONG LIMITED | 8 |
| 註冊證持有商 | SYNCO (H.K.) LIMITED | 2 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 2 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 1 |
| 註冊證持有商 | FP HEALTHCARE LIMITED | 1 |
| 註冊證持有商 | 其餘 2 項 | 2 |
| 製劑類別 | 單一成分 | 8 |
| 製劑類別 | 複方 | 8 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 16 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-perindopril-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**：腎臟疾病、肝臟疾病、膽囊疾病、血管性水腫（含後天性、遺傳性及 RAAS 阻斷劑誘發型）、嗜中性白血球低下、顆粒球缺乏症、低血壓、結締組織疾病、骨與軟骨疾病、腎動脈阻塞、輸尿管積膿。這些來自知識圖譜，並非仿單內容。
- **藥物交互作用**：共查得 213 筆。重大等級包括**檸檬酸鉀 (Potassium citrate)** 與**碳酸氫鉀 (Potassium bicarbonate)**（高血鉀風險）。中度等級包括二甲雙胍、多種 SGLT2 抑制劑與 DPP-4 抑制劑、多種皮質類固醇、阿斯匹靈、嗎啡、安非他酮等。
- **與預測適應症相關的提醒**：ACE 抑制劑可能在腎動脈狹窄的情況下誘發急性腎損傷。惡性高血壓腎病變的患者常有腎功能受損，使用時需特別謹慎。

仿單的警語與禁忌資料尚未取得，完整安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有臨床試驗，文獻僅 1 篇且間接相關，證據只達 L4，高分主要來自模型預測。
- 此適應症本身屬高風險族群（腎功能受損），而仿單安全性資料尚未取得，不宜貿然推進。

**若要推進需要：**
- 取得香港衛生署仿單，確認警語、禁忌與核准適應症
- 補充 perindopril 詳細的作用機轉資料
- 系統性搜尋惡性高血壓或高血壓腎病變中 ACE 抑制劑的臨床研究
- 評估腎功能、血鉀與腎動脈狹窄的監測計畫
- 其他預測適應症（惡性腎血管性高血壓、肺高壓等）證據更少或僅限動物研究，也尚未達到推進條件

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「共 16 張有效，列 5 張」→ 指向快速總覽與表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: perindopril erbumine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 16 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

