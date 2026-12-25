---
layout: default
title: Erdafitinib
parent: 僅模型預測 (L5)
nav_order: 331
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Erdafitinib：預測新適應症為肺動脈高壓 (Pulmonary Hypertension)（證據等級 L5）。原適應症：本次整理的資料中未載明"
monitor_inn: "Erdafitinib"
predicted_indications: ["pulmonary hypertension", "kyphoscoliotic heart disease", "amenorrhea (disease)", "rheumatoid arthritis", "amyotrophic lateral sclerosis", "brachydactyly-syndactyly syndrome"]
---

# Erdafitinib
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

## Erdafitinib：從（原適應症資料未提供）到肺動脈高壓
{: .text-alpha }

## 一句話總結

Erdafitinib 是一種泛 FGFR（FGFR1-4）酪胺酸激酶抑制劑，目前在香港已有上市許可證，但本報告所整理的資料中未載明其核准適應症。
TxGNN 模型預測它可能對**肺動脈高壓 (Pulmonary Hypertension)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持，僅屬模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本次整理的資料中未載明 |
| 預測新適應症 | 肺動脈高壓 (Pulmonary Hypertension) |
| TxGNN 預測分數 | 0.9938 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

Erdafitinib 是泛 FGFR（FGFR1-4）酪胺酸激酶抑制劑。FGF/FGFR 訊號與肺動脈高壓中的肺血管重塑、平滑肌及內皮細胞增生有關，因此理論上存在機轉連結。

不過，這項預測純粹來自計算模型，目前沒有臨床試驗或文獻佐證。激酶抑制劑也可能帶來心血管與體液相關的毒性，加上已記錄 100 筆藥物交互作用，會讓安全性評估更複雜。目前沒有臨床證據支持將其用於肺動脈高壓。

根據美國 FDA 核准的 Erdafitinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「根據體外試驗數據，erdafitinib是一種激酶抑制劑，可與FGFR1、FGFR2、FGFR3及FGFR4結合並抑制其酵素活性。在表現FGFR基因變異（包括點突變、擴增及融合）的細胞株中，erdafitinib抑制了FGFR磷酸化及訊號傳遞，並降低了細胞存活率。」英文原文："Erdafitinib is a kinase inhibitor that binds to and inhibits enzymatic activity of FGFR1, FGFR2, FGFR3 and FGFR4 based on in vitro data. Erdafitinib inhibited FGFR phosphorylation and signaling and decreased cell viability in cell lines expressing FGFR genetic alterations, including point mutations, amplifications, and fusions."（[DailyMed: Balversa (erdafitinib) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a8aa5c0-6c92-4566-8c45-e8f4d1fc20ee)，版本日期 2025-10-24；查閱日期 2026-11-19）。

### 其他預測適應症（皆為 L5，建議 Hold）

| 排名 | 預測疾病 | TxGNN 分數 | 備註 |
|------|---------|-----------|------|
| 2 | 脊柱後側彎性心臟病 | 0.9927 | 與 FGFR 抑制無明確機轉關聯，可能反映與肺動脈高壓的網絡接近性 |
| 3 | 閉經 | 0.9926 | FGFR 功能喪失才會致病，抑制預期無治療效果 |
| 4 | 類風濕性關節炎 | 0.9925 | FGFR 與滑膜纖維母細胞活化有關，但未經驗證；僅有 1 篇一般性激酶抑制劑綜述 |
| 5 | 肌萎縮性脊髓側索硬化症 (ALS) | 0.9906 | FGF 訊號在 ALS 模型中失調，但方向與治療相關性不明 |
| 6 | 短指併指症候群 | 0.9903 | 先天發育異常，成人藥物治療不太可能逆轉 |

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

針對首要預測（肺動脈高壓）目前無相關文獻。

在排名第 4 的類風濕性關節炎預測下，僅有以下一篇一般性文獻，與 erdafitinib 用於類風濕性關節炎無直接關聯：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31862477](https://pubmed.ncbi.nlm.nih.gov/31862477/) | 2020 | Review | Pharmacological Research | FDA 核准小分子蛋白激酶抑制劑的性質更新，涵蓋 2019 年核准的 erdafitinib 等藥物 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66726 | BALVERSA TABLETS 3MG | 單一成分 | JOHNSON & JOHNSON (HONG KONG) LTD. | 有效 |
| HK-66727 | BALVERSA TABLETS 4MG | 單一成分 | JOHNSON & JOHNSON (HONG KONG) LTD. | 有效 |
| HK-66728 | BALVERSA TABLETS 5MG | 單一成分 | JOHNSON & JOHNSON (HONG KONG) LTD. | 有效 |

<!-- licenses:end -->

上表所列許可證均為單方，持證商為 Johnson & Johnson (Hong Kong) Ltd.。

<!-- review:begin hk-lic-20261201s-erdafitinib-1 -->

> **查核更正（2026-12-01）**：原文為「三張許可證均為單方、有效狀態，持證商為 Johnson & Johnson (Hong Kong) Ltd.。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-erdafitinib-1 -->

---

<!-- review:begin hk-lf-20261225-erdafitinib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Erdafitinib 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | erdafitinib | 3 |
| 註冊證持有商 | JOHNSON & JOHNSON (HONG KONG) LTD. | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-erdafitinib-1 -->

## 細胞毒性

Erdafitinib 屬標靶抗腫瘤藥物（FGFR 激酶抑制劑），不是傳統細胞毒性化療藥物。

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（FGFR 酪胺酸激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

---

## 安全性考量

- **藥物交互作用**：已記錄 100 筆交互作用，以下為部分主要項目：
  - **嚴重 (Major)**：Cholecalciferol、Dexamethasone、Calcium Phosphate、Calcifediol、Calcitriol、Calcium acetate、Clarithromycin、Magnesium oxide、Magnesium sulfate、Magnesium chloride
  - **中度 (Moderate)**：Metformin、Loperamide、Saxagliptin、Eliglustat、Empagliflozin、Linagliptin、Naldemedine、Naloxegol、Prucalopride、Rifaximin

其餘警語與禁忌症資料請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症都只有模型預測（L5），沒有臨床試驗，也沒有 erdafitinib 專屬的文獻支持。
- 肺動脈高壓雖有 FGFR 訊號的理論依據，但缺乏實證；同時缺少仿單安全性資料與作用機轉資料，無法進入安全性篩選。

**若要推進需要：**
- 取得香港衛生署仿單（警語、禁忌症、核准適應症）並完成解析
- 補充 DrugBank 的作用機轉資料
- 進行肺動脈高壓相關的前臨床研究（如 FGFR 抑制於肺血管重塑模型）與文獻系統性檢索
- 評估 FGFR 抑制劑在肺動脈高壓族群的心血管與體液相關安全風險
- 審視 100 筆藥物交互作用，特別是 Major 等級者，作為風險管理依據

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Balversa (erdafitinib) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a8aa5c0-6c92-4566-8c45-e8f4d1fc20ee) |
| 2026-12-01 | 「三張均單方、有效」→「上表所列均為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

