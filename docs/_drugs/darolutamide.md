---
layout: default
title: Darolutamide
parent: 僅模型預測 (L5)
nav_order: 246
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Darolutamide"
predicted_indications: ["homozygous familial hypercholesterolemia", "multiple endocrine neoplasia", "HIV infectious disease"]
description: "Darolutamide：預測新適應症為Homozygous familial hypercholesterolemia（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Darolutamide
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

## Darolutamide: Homozygous familial hypercholesterolemia
{: .text-alpha }

## 一句話總結

Darolutamide 是一種非類固醇雄激素受體拮抗劑，已在香港取得上市許可。
TxGNN 模型預測它可能對**多發性內分泌腫瘤 (Multiple Endocrine Neoplasia)** 有效，但目前僅有 **2 個相關性低的臨床試驗**，且**沒有直接文獻**支持，整體證據薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Homozygous familial hypercholesterolemia |
| TxGNN 預測分數 | 0.9911 |
| 證據等級 | L5（僅有間接的臨床試驗，無直接研究） |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

> 說明：TxGNN 排名第 1 的預測為家族性高膽固醇血症（分數 0.9911），但該預測沒有任何試驗或文獻支持，機轉上也無合理關聯。本報告以有間接臨床試驗線索的「多發性內分泌腫瘤」為主要分析對象，其餘預測列於「其他預測適應症」。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Darolutamide 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Darolutamide為一種雄激素受體（AR）抑制劑。Darolutamide可競爭性抑制雄激素結合、AR核轉位及AR介導的轉錄。其主要代謝物ketodarolutamide在體外表現出與darolutamide相似的活性。」英文原文："Darolutamide is an androgen receptor (AR) inhibitor. Darolutamide competitively inhibits androgen binding, AR nuclear translocation, and AR-mediated transcription. A major metabolite, ketodarolutamide, exhibited similar in vitro activity to darolutamide."（[DailyMed: Nubeqa (darolutamide) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a7cb212-56e4-4b9d-a73d-bfee7fe4735e)，版本日期 2026-09-28；查閱日期 2026-11-19）。已知 Darolutamide 為非類固醇雄激素受體拮抗劑，透過阻斷雄激素受體訊號發揮作用。

多發性內分泌腫瘤（MEN1/MEN2）是由特定基因變異（如 MEN1、RET）引起的遺傳性腫瘤症候群，目前沒有證據顯示其腫瘤生長依賴雄激素受體。

**整體來看，此預測缺乏機轉支持，應視為假說生成而非可行動的結論。**

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT07795177](https://clinicaltrials.gov/study/NCT07795177) | Phase 2 | 尚未招募 | 40 | 以空間多組學預測轉移性荷爾蒙敏感性前列腺癌接受雄激素剝奪治療合併新一代內分泌藥物的療效；實為前列腺癌研究，與多發性內分泌腫瘤無直接關聯 |
| [NCT03878524](https://clinicaltrials.gov/study/NCT03878524) | Phase 1 | 已終止 | 2 | SMMART PRIME 精準腫瘤平台試驗，僅收案 2 人即終止，無可用的療效或安全性訊號 |

兩個試驗的相關性評級均為 C（低）。

---

## 文獻證據

目前無針對多發性內分泌腫瘤的相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66877 | NUBEQA TABLETS 300MG | 單一成分 | BAYER HEALTHCARE LIMITED | 有效 |

<!-- licenses:end -->

---

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶／荷爾蒙類藥物（雄激素受體拮抗劑），非傳統細胞毒性藥物 |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

---

## 安全性考量

- **藥物交互作用**：資料庫共查得 100 筆交互作用，以下為部分重點：
  - **嚴重 (Major)**：Dexamethasone、Eluxadoline、Rosuvastatin
  - **中度 (Moderate)**：Clarithromycin、Empagliflozin、Glyburide、Repaglinide、Simvastatin、Sulfasalazine、Cobicistat、Deferasirox、Eltrombopag 等
  - **輕微 (Minor)**：Aprepitant、Cimetidine、Miconazole

其他警語與禁忌症請參考原廠仿單。

---

## 其他預測適應症

以下預測皆僅有模型分數，**無臨床試驗支持**，建議決策均為 Hold：

| 排名 | 預測疾病 | 分數 | 證據等級 | 評估 |
|-----|---------|------|---------|------|
| 1 | 同合子家族性高膽固醇血症 | 0.9911 | L5 | 病因為 LDL 受體路徑缺陷，無機轉關聯 |
| 3 | HIV 感染 | 0.9904 | L5 | 雄激素受體拮抗無抗病毒作用；且 DDI 負擔高，不利於抗反轉錄病毒治療者 |

---

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症均缺乏機轉依據，且沒有任何已完成的 RCT 或直接文獻支持。唯一的間接臨床試驗實為前列腺癌研究，與多發性內分泌腫瘤無關。

**若要推進需要：**
- 補齊作用機轉資料，並釐清雄激素受體訊號是否與預測疾病有生物學關聯
- 取得香港許可證的核准適應症與仿單警語、禁忌症
- 進行針對預測疾病的前臨床或文獻回顧，確認是否存在任何直接證據
- 若考慮用於合併多種用藥的族群，需先建立 DDI 管理方案

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Nubeqa (darolutamide) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a7cb212-56e4-4b9d-a73d-bfee7fe4735e) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

