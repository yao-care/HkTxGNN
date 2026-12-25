---
layout: default
title: Human Immunoglobulin G
parent: 僅模型預測 (L5)
nav_order: 442
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Human Immunoglobulin G：預測新適應症為嚴重非增殖性糖尿病視網膜病變 (Severe Nonproliferative Diabetic Retinopathy)（證據等級 L5）。原適應症：資料未載明"
monitor_inn: "Human immunoglobulin G"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "drug-induced osteoporosis"]
---

# Human Immunoglobulin G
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

## Human immunoglobulin G：從免疫球蛋白製劑既有用途到嚴重非增殖性糖尿病視網膜病變
{: .text-alpha }

## 一句話總結

Human immunoglobulin G（人類免疫球蛋白 G）是在香港已上市的靜脈注射免疫球蛋白製劑，但本報告所整理的資料中並未載明其核准適應症。
TxGNN 模型預測它可能對**嚴重非增殖性糖尿病視網膜病變 (Severe Nonproliferative Diabetic Retinopathy)** 有效，
然而目前**沒有任何臨床試驗或文獻**支持，僅屬模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明 |
| 預測新適應症 | 嚴重非增殖性糖尿病視網膜病變 (Severe Nonproliferative Diabetic Retinopathy) |
| TxGNN 預測分數 | 0.9975 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Human Immunoglobulin G 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「ASCENIV 是用於原發性體液免疫缺乏（PI）病人的替代療法。ASCENIV 提供廣譜的調理性及中和性 IgG 抗體，可對抗細菌及病毒病原體及其毒素。」英文原文："ASCENIV is a replacement therapy for patients with primary humoral immunodeficiency (PI). ASCENIV provides a broad spectrum of opsonizing and neutralizing IgG antibodies against bacterial and viral pathogens and their toxins."（[DailyMed: Asceniv (human immunoglobulin g) prescribing information, ADMA Biologics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d74f4360-3b51-496c-96fb-84c3976958d2)，版本日期 2026-09-29；查閱日期 2026-11-19）。根據已知資訊，人類免疫球蛋白 G 是一類免疫調節性的血漿衍生製劑，但本次資料並未提供其原適應症與機轉，因此無法建立與新適應症之間的機轉連結。

理論上，免疫球蛋白可能透過免疫調節作用，影響發炎或補體介導的視網膜微血管損傷，因此糖尿病視網膜病變在概念上並非完全不可想像。但這純屬推測，沒有任何所提供的證據支持。

此外，糖尿病視網膜病變已有成熟的標準治療（抗 VEGF、雷射、血糖控制），療效明確，目前看不出全身性使用 IgG 的明確理由。0.9975 的分數是模型輸出，不等同於臨床有效性。

### 其他預測適應症（供參考）

以下預測同樣僅有模型分數，無任何臨床試驗或文獻佐證，證據等級皆為 L5，建議皆為 Hold：

| 排名 | 預測適應症 | TxGNN 分數 | 備註 |
|------|-----------|-----------|------|
| 2 | 糖尿病視網膜病變 | 0.9963 | 無明確機轉依據，標準治療已完善 |
| 3 | 藥物引起的骨質疏鬆 | 0.9937 | 骨代謝並非 IgG 的既知作用標的 |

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
| HK-61283 | INTRATECT SOLUTION FOR INFUSION 2.5G/50ML | 單一成分 | CHONG LAP (HK) CO LTD | 有效 |
| HK-61287 | INTRATECT SOLUTION FOR INFUSION 5G/100ML | 單一成分 | CHONG LAP (HK) CO LTD | 有效 |
| HK-43941 | PENTAGLOBIN INJ 50MG/ML | 複方 | CHONG LAP (HK) CO LTD | 有效 |

<!-- licenses:end -->

上表許可證包括單一成分與複方製劑（PENTAGLOBIN 為複方），持證商為 CHONG LAP (HK) CO LTD。

<!-- review:begin hk-lic-20261124d-human_immunoglobulin_g-1 -->

> **查核更正（2026-11-24）**：原文為「三張許可證均為有效的單一成分許可證，」。已更正：依衞生署藥物辦公室註冊名單的成分欄（activeIng，以「;」分隔），原句的單一成分／複方說法跟註冊名單不符（事實層原本以「;;」切成分，每張都算成單一成分；2026-11-24 起依本站成分欄切分）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124d-human_immunoglobulin_g-1 -->

---

<!-- review:begin hk-lf-20261225-human_immunoglobulin_g-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Human Immunoglobulin G 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | human immunoglobulin G | 2 |
| 有效成分組合（註冊名單原文） | human immunoglobulin A; human immunoglobulin G; human immunoglobulin M | 1 |
| 註冊證持有商 | CHONG LAP (HK) CO LTD | 3 |
| 製劑類別 | 單一成分 | 2 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-human_immunoglobulin_g-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症均僅有 TxGNN 模型分數（證據等級 L5），沒有臨床試驗、文獻或機轉資料支持。
- 糖尿病視網膜病變已有療效明確的標準治療，且缺乏全身性使用 IgG 的合理依據，目前不宜推進。

**若要推進需要：**
- 取得香港衛生署核准的仿單，確認原適應症、警語與禁忌症。
- 補充 IgG 的作用機轉資料，並評估其與糖尿病視網膜病變（或其他預測適應症）的機轉關聯。
- 進行系統性文獻與臨床試驗檢索，確認是否存在任何前臨床或臨床證據。
- 評估給藥途徑的相容性（目前為靜脈輸注製劑，眼科用途的可行性尚未評估）。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Asceniv (human immunoglobulin g) prescribing information, ADMA Biologics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d74f4360-3b51-496c-96fb-84c3976958d2) |
| 2026-11-24 | 「三張許可證均為有效的單一成分許可證，」→「上表許可證包括單一成分與複方製劑（PEN」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

