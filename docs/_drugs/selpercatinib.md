---
layout: default
title: Selpercatinib
parent: 僅模型預測 (L5)
nav_order: 805
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "SELPERCATINIB"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura"]
description: "Selpercatinib：預測新適應症為肺高壓 (pulmonary hypertension)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Selpercatinib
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

## Selpercatinib: 肺高壓 (pulmonary hypertension)
{: .text-alpha }

## 一句話總結

Selpercatinib 是選擇性 RET 激酶抑制劑，在香港以 RETSEVMO 品名上市。
TxGNN 模型預測它可能對**肺高壓 (Pulmonary Hypertension)** 有效，但目前**沒有臨床試驗**，檢索到的 3 篇文獻也都與肺高壓無直接關聯，證據僅限於模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 肺高壓 (pulmonary hypertension) |
| TxGNN 預測分數 | 0.9918 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Selpercatinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Selpercatinib是一種激酶抑制劑。Selpercatinib可抑制野生型RET及多種突變RET異構體，以及VEGFR1和VEGFR3，其IC 50值介於0.92 nM至67.8 nM之間。在其他酵素分析中，selpercatinib在較高但仍可於臨床上達到的濃度下，亦可抑制FGFR 1、2及3。」英文原文："Selpercatinib is a kinase inhibitor. Selpercatinib inhibited wild-type RET and multiple mutated RET isoforms as well as VEGFR1 and VEGFR3 with IC 50 values ranging from 0.92 nM to 67.8 nM. In other enzyme assays, selpercatinib also inhibited FGFR 1, 2, and 3 at higher concentrations that were still clinically achievable."（[DailyMed: Retevmo (selpercatinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7fa848ba-a59c-4144-9f52-64d090f4d828)，版本日期 2026-09-11；查閱日期 2026-11-19）。已知 Selpercatinib 是一種高度選擇性的 RET 激酶抑制劑，檢索到的文獻顯示其用於 RET 驅動的癌症（RET 融合陽性非小細胞肺癌、多發性內分泌腫瘤 2B 型的甲狀腺髓質癌）。

目前資料中並未建立 RET 抑制與肺血管重塑之間的機轉路徑。過去曾有帶有 PDGFR 等其他標靶的多激酶抑制劑被探索用於肺動脈高壓，但 Selpercatinib 對 RET 的選擇性很高，這類經驗無法直接套用。

因此，0.9905 的預測分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據，目前尚無生物學或臨床證據支持。

其他預測的新適應症（偏頭痛 0.9917、腦幹先兆偏頭痛 0.9905）同樣沒有任何臨床試驗或文獻，也同為 L5、Hold。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [34178121](https://pubmed.ncbi.nlm.nih.gov/34178121/) | 2021 | 回溯性分析 | Ther Adv Med Oncol | 透過用藥可近計畫治療的 RET 融合陽性非小細胞肺癌真實世界療效分析（與肺高壓無關） |
| [39372206](https://pubmed.ncbi.nlm.nih.gov/39372206/) | 2024 | 真實世界藥物警戒研究 | Front Pharmacol | 以 FDA 不良事件通報系統比較 pralsetinib 與 selpercatinib 的不良事件差異 |
| [41918669](https://pubmed.ncbi.nlm.nih.gov/41918669/) | 2026 | 個案報告 | Cureus | RET M918T 突變 MEN2B 轉移性甲狀腺髓質癌的長期管理與標靶治療挑戰 |

以上文獻皆非針對肺高壓，應是僅因藥名被檢索到，不能作為支持新適應症的證據。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67999 | RETSEVMO CAPSULES 40MG | 單一成分 | ELI LILLY ASIA, INC. | 有效 |
| HK-68000 | RETSEVMO CAPSULES 80MG | 單一成分 | ELI LILLY ASIA, INC. | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單方，持證商為 ELI LILLY ASIA, INC.。

<!-- review:begin hk-lic-20261201s-selpercatinib-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證皆為單方、有效，持證商為 ELI LILLY ASIA, INC.。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-selpercatinib-1 -->

---

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（選擇性 RET 激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

---

## 安全性考量

- **藥物交互作用**：本報告彙整的資料顯示共有 100 筆交互作用紀錄，以下為部分列出的項目：
  - **重大 (Major)**：Famotidine、Ranitidine、Cimetidine、Omeprazole、Rabeprazole、Dexlansoprazole（制酸劑／氫離子幫浦抑制劑類）、Aprepitant、Dexamethasone、Clarithromycin、Magnesium oxide
  - **中度 (Moderate)**：Hydrocortisone、Triamcinolone、Betamethasone、Budesonide、Pioglitazone、Saxagliptin、Loperamide、Bisacodyl、Polyethylene glycol

其餘警語與禁忌症資料缺漏，請參考原廠仿單。對於肺高壓或偏頭痛這類慢性非致命疾病，如此大量的交互作用，加上此類藥物已知的安全負擔，使風險效益評估明顯不利。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 肺高壓預測僅來自 TxGNN 模型（深度學習）分數，無臨床試驗，文獻亦與肺高壓無關，證據等級為 L5。
- RET 抑制與肺血管病變之間沒有已建立的機轉連結，且藥物交互作用多，用於非腫瘤適應症的風險效益不佳。

**若要推進需要：**
- 補齊作用機轉（MOA）資料，並評估 RET 訊號與肺血管重塑的生物學關聯
- 取得前臨床研究（如肺高壓動物模型或細胞實驗）證據
- 取得香港衛生署核准適應症與仿單中的警語、禁忌症
- 完整評估安全性（特別是心血管與藥物交互作用），再決定是否進入下一階段

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Retevmo (selpercatinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7fa848ba-a59c-4144-9f52-64d090f4d828) |
| 2026-12-01 | 「兩張皆單方、有效」→「上表所列皆為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

