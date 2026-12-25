---
layout: default
title: Captopril
parent: 僅模型預測 (L5)
nav_order: 156
evidence_level: L5
indication_count: 3
monitor_inn: "CAPTOPRIL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism"]
last_modified_at: 2026-11-24
description: "Captopril：預測新適應症為惡性高血壓性腎病 (malignant hypertensive renal disease)（證據等級 L5）。香港藥劑製品註冊：12 張（有效 12 張）"
---

# Captopril
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Captopril：血管收縮素轉換酶抑制劑 → 惡性高血壓性腎病 (malignant hypertensive renal disease)
{: .text-alpha }

## 一句話總結

Captopril 是一種血管收縮素轉換酶（ACE）抑制劑，屬降血壓類藥物。
TxGNN 模型預測它可能對**惡性高血壓性腎病 (malignant hypertensive renal disease)** 有效，
但目前**沒有臨床試驗**，僅有 **1 篇文獻**（為診斷用途的病例報告），證據相當有限。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 惡性高血壓性腎病 (malignant hypertensive renal disease) |
| TxGNN 預測分數 | 0.9928 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 12 張／共 12 張） |
| 許可證數 | 12 張（有效 12 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Captopril 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Captopril錠劑的作用機轉尚未完全闡明。其對高血壓及心臟衰竭的有益作用，似乎主要來自對腎素-血管收縮素-醛固酮系統的抑制。」英文原文："The mechanism of action of captopril tablets have not yet been fully elucidated. Its beneficial effects in hypertension and heart failure appear to result primarily from suppression of the renin-angiotensin-aldosterone system."（[DailyMed: captopril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ccbffd30-4b21-4522-bdb8-abba8d592017)，版本日期 2026-11-11；查閱日期 2026-11-19）。就已知的藥物類別而言，Captopril 是 ACE 抑制劑，可減少血管收縮素 II 所媒介的血管收縮與醛固酮分泌。

惡性高血壓合併腎臟受損，與腎素—血管收縮素系統（RAS）過度活化密切相關，因此從機轉上看，ACE 抑制劑用於此病在生物學上是合理的。

不過，目前取得的唯一文獻是一例以 Captopril 腎圖進行診斷的病例報告，患者最終是腎細胞癌，並非惡性高血壓性腎病，也沒有提供治療效果的證據。此外，ACE 抑制劑用於高血壓合併腎功能不全的患者時，有急性腎損傷與高血鉀的風險，雙側腎動脈狹窄者尤需注意。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [28902735](https://pubmed.ncbi.nlm.nih.gov/28902735/) | 2017 | 病例報告 | Clinical Nuclear Medicine | Captopril 腎圖呈陽性，但無腎動脈狹窄，實為巨大嫌色細胞腎細胞癌；腎切除後腎素依賴型高血壓緩解。屬診斷用途，無治療證據 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-44589 | CAPRIL TAB 25MG | 單一成分 | APT PHARMA LIMITED | 有效 |
| HK-59936 | CAPTOPRIL FARMOZ TAB 50MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-36331 | APO-CAPTO TAB 25MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-41933 | RILCAPTON TAB 25MG | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |
| HK-42701 | CAPTOPRIL STADA 25 TAB 25MG | 單一成分 | STADA PHARMACEUTICALS (ASIA) LIMITED | 有效 |

上表列出其中 5 張（共 12 張）。

<!-- licenses:end -->

<!-- review:begin hk-lic-20261201s-captopril-1 -->

> **查核更正（2026-12-01）**：原文為「本地資料共有 12 張有效的單方許可證，此處僅列出 5 張。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-captopril-1 -->

<!-- review:begin hk-lf-20261225-captopril-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Captopril 在資料中有 12 項註冊，其中 12 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | captopril | 12 |
| 註冊證持有商 | HIND WING CO LTD | 4 |
| 註冊證持有商 | TRENTON-BOMA LTD | 2 |
| 註冊證持有商 | STAR MEDICAL SUPPLIES LTD | 2 |
| 註冊證持有商 | APT PHARMA LIMITED | 1 |
| 註冊證持有商 | STADA PHARMACEUTICALS (ASIA) LIMITED | 1 |
| 註冊證持有商 | 其餘 2 項 | 2 |
| 製劑類別 | 單一成分 | 12 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 12 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-captopril-1 -->

## 安全性考量

- **藥物交互作用**：已查得 100 筆交互作用紀錄，其中多為中度，例如與糖皮質激素（Hydrocortisone、Dexamethasone、Betamethasone、Budesonide、Triamcinolone）、降血糖藥（Metformin、Alogliptin、Canagliflozin、Dapagliflozin、Empagliflozin）、Bupropion、Morphine、阿斯匹靈等併用。制酸劑（氫氧化鋁、碳酸鈣）為輕度。
- **臨床注意**：ACE 抑制劑用於高血壓合併腎功能不全者，需留意急性腎損傷與高血鉀，尤其是雙側腎動脈狹窄的患者。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 機轉上合理且分數很高（0.9928），但沒有任何直接研究此疾病治療效果的臨床試驗或文獻，唯一文獻僅為診斷用途的病例報告，證據等級為 L5。
- 惡性高血壓合併腎功能受損時使用 ACE 抑制劑有腎損傷與高血鉀風險，需先釐清安全性。

**若要推進需要：**
- 針對惡性高血壓性腎病的臨床研究或回溯性世代分析，評估療效與腎功能結果
- 完整的作用機轉資料
- 香港原廠仿單的警語與禁忌症
- 腎功能與血鉀監測方案，以及雙側腎動脈狹窄患者的排除標準

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: captopril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ccbffd30-4b21-4522-bdb8-abba8d592017) |
| 2026-12-01 | 「12 張有效單方，列 5 張」→ 刪除 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 12 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

