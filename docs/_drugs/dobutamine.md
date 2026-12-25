---
layout: default
title: Dobutamine
parent: 僅模型預測 (L5)
nav_order: 287
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Dobutamine：預測新適應症為禿髮 (Alopecia)（證據等級 L5）。原適應症：本次彙整資料未載明"
monitor_inn: "DOBUTAMINE"
predicted_indications: ["alopecia", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "open-angle glaucoma", "Raynaud disease", "primary hereditary glaucoma", "headache disorder", "hypertrichosis (disease)", "migraine disorder"]
---

# Dobutamine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## Dobutamine：從（原適應症未登載）到禿髮（Alopecia）
{: .text-alpha }

## 一句話總結

Dobutamine 是靜脈注射用的 β1 腎上腺素受體促效劑（強心藥），香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表，但本次彙整的資料未載明原核准適應症。
TxGNN 模型預測它可能對**禿髮 (Alopecia)** 有效，但目前**沒有臨床試驗**，只有 **1 篇**相關度很低的獸醫病例報告。
整體而言，這是純模型預測，缺乏實際證據，也找不到合理的藥理機轉。

<!-- review:begin hk-lic-20261201s-dobutamine-1 -->

> **查核更正（2026-12-01）**：原文為「Dobutamine 是靜脈注射用的 β1 腎上腺素受體促效劑（強心藥），香港已有 4 張有效許可證，但本次彙整的資料未載明原核准適應症。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-dobutamine-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本次彙整資料未載明 |
| 預測新適應症 | 禿髮 (Alopecia) |
| TxGNN 預測分數 | 0.9985 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Dobutamine 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Dobutamine hydrochloride 是一種直接作用的正性肌力藥，其主要活性源於刺激心臟的 β 受體，同時產生相對輕微的變時性、升壓、致心律不整及血管擴張作用。它不像 dopamine 那樣會引起內源性 norepinephrine 的釋放。」英文原文："Dobutamine hydrochloride is a direct-acting inotropic agent whose primary activity results from stimulation of the beta-receptors of the heart while producing comparatively mild chronotropic, hypertensive, arrhythmogenic, and vasodilative effects. It does not cause the release of endogenous norepinephrine, as does dopamine."（[DailyMed: Dobutamine Hydrochloride In Dextrose (dobutamine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b17b98b-e06d-42ed-925f-69aa2699dead)，版本日期 2023-09-08；查閱日期 2026-11-19）。Dobutamine 屬於 β1 腎上腺素受體促效劑類的強心藥（inotrope），靜脈輸注給藥，用於需要心肌收縮支持的情況。

**這個預測的機轉合理性很低。** Dobutamine 的 β 腎上腺素作用在毛囊週期調控中沒有已知角色。高分來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而不是生物學證據，也不是來自 dobutamine 本身的藥理。

排名較前的其他預測（先天性毛髮稀少、圓形禿、多毛症等）同樣缺乏機轉與臨床依據。圓形禿屬自體免疫疾病，dobutamine 沒有相關的免疫調節作用。多毛症是 minoxidil 的副作用，誘發毛髮生長也不是 dobutamine 有意義的再利用目標。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [41046802](https://pubmed.ncbi.nlm.nih.gov/41046802/) | 2025 | 病例報告（獸醫） | Journal of Veterinary Cardiology | 一隻貓因 minoxidil 中毒導致心衰竭，住院期間因低血壓使用 dobutamine；並非以 dobutamine 治療禿髮 |

此篇文獻僅是 minoxidil 中毒病例中的併用處置，不能支持 dobutamine 對禿髮的療效。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68119 | DOBUTAMINE CONCENTRATE FOR SOLUTION FOR INFUSION 250MG/20ML | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-40604 | DOBUTAMINE HCL INJ 250MG/20ML (HOSPIRA) | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-63922 | DOBUTEL CONCENTRATE FOR SOLUTION FOR INFUSION 250MG/5ML | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |
| HK-66677 | DOBUTAMINE-HAMELN CONCENTRATE FOR SOLUTION FOR INFUSION 250MG/20ML | 單一成分 | MEKIM LTD | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-dobutamine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Dobutamine 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | dobutamine (as hydrochloride) | 4 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 1 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 1 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 1 |
| 註冊證持有商 | MEKIM LTD | 1 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-dobutamine-1 -->

## 安全性考量

- **禁忌／需謹慎的疾病（來自知識圖譜的藥物－疾病禁忌關聯，非仿單內容）**：高血壓、低血鉀症、心房顫動、主動脈瓣狹窄（含瓣膜疾病、主動脈瓣上狹窄）、心肌梗塞（含冠狀動脈血栓）、血紅素病變、肥厚性心肌病變（含家族性）。
- **藥物交互作用**：資料庫共收錄 100 筆交互作用，以下為其中的中度等級項目：
  - 降血糖藥物：acarbose、albiglutide、alogliptin、metformin、pioglitazone、canagliflozin、chlorpropamide、dapagliflozin、dulaglutide、empagliflozin、linagliptin、repaglinide、semaglutide、liraglutide、胰島素（aspart、degludec）
  - 其他：cimetidine、diethylpropion、phentermine、vancomycin
- **用藥途徑相關**：dobutamine 僅為靜脈給藥，具心律不整風險；用於毛髮疾病並不合理。

其餘警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測全為 L5 等級，沒有臨床試驗，也沒有支持性文獻；唯一一篇文獻只是 minoxidil 中毒的獸醫病例。
- 高分來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據；缺乏藥理依據，且 dobutamine 只能靜脈給藥，具心血管風險，不適合毛髮疾病的長期治療。

**若要推進需要：**
- 補齊香港仿單的核准適應症、警語與禁忌資料
- 補齊作用機轉資料，並重新評估與禿髮的機轉關聯
- 先做前臨床（如毛囊模型）研究，確認是否有任何生物學訊號
- 評估局部給藥等替代途徑的可行性
- 建議將資源轉向機轉與證據更完整的候選藥物

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Dobutamine Hydrochloride In Dextrose (dobutamine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b17b98b-e06d-42ed-925f-69aa2699dead) |
| 2026-12-01 | 「已有 4 張有效許可證」→ 指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

