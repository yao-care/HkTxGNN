---
layout: default
title: Pemigatinib
parent: 僅模型預測 (L5)
nav_order: 675
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Pemigatinib：預測新適應症為多發性內分泌腫瘤 (Multiple Endocrine Neoplasia)（證據等級 L5）。原適應症：資料未載明"
monitor_inn: "Pemigatinib"
predicted_indications: ["multiple endocrine neoplasia", "amenorrhea (disease)", "HER2 positive breast carcinoma", "cytomegalovirus infection", "malignant catarrh", "infectious bovine rhinotracheitis", "amyotrophic lateral sclerosis", "amyotrohpic lateral sclerosis type 22", "axial spondylometaphyseal dysplasia"]
---

# Pemigatinib
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Pemigatinib：從（原適應症未載明）到多發性內分泌腫瘤
{: .text-alpha }

## 一句話總結

Pemigatinib 是一種選擇性 FGFR1-3 抑制劑，香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表，但本報告所整理的資料中未載明其核准適應症。
TxGNN 模型預測它可能對**多發性內分泌腫瘤 (Multiple Endocrine Neoplasia)** 有效，但目前**沒有臨床試驗與文獻**支持，僅屬於模型預測。

<!-- review:begin hk-lic-20261201s-pemigatinib-1 -->

> **查核更正（2026-12-01）**：原文為「Pemigatinib 是一種選擇性 FGFR1-3 抑制劑，目前在香港已有 3 張有效許可證，但本報告所整理的資料中未載明其核准適應症。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-pemigatinib-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明 |
| 預測新適應症 | 多發性內分泌腫瘤 (Multiple Endocrine Neoplasia) |
| TxGNN 預測分數 | 0.9971 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Pemigatinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Pemigatinib是一種小分子激酶抑制劑，以FGFR1、2及3為標靶，其IC 50值低於2 nM。Pemigatinib在體外亦可抑制FGFR4，所需濃度約為抑制FGFR1、2及3之濃度的100倍。」英文原文："Pemigatinib is a small molecule kinase inhibitor that targets FGFR1, 2 and 3 with IC 50 values of less than 2 nM. Pemigatinib also inhibited FGFR4 in vitro at a concentration approximately 100 times higher than those that inhibit FGFR1, 2, and 3."（[DailyMed: Pemazyre (pemigatinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9e1f2222-1d89-4e63-989c-ccebe2ab1eb4)，版本日期 2026-06-09；查閱日期 2026-11-19）。根據已知資訊，Pemigatinib 屬於 FGFR1-3 選擇性抑制劑（激酶抑制劑類別），透過阻斷 FGFR 訊號傳遞來抑制腫瘤生長。

多發性內分泌腫瘤 (MEN) 主要由 MEN1 功能喪失突變與 RET 活化突變所驅動。目前整理的資料中，並未確立 FGFR 路徑與 MEN 之間的直接關聯。因此，這個預測目前僅是計算層面的推論，機轉上的合理性有待進一步驗證。

TxGNN 分數雖然很高（0.9971），但高分不等於有臨床證據，仍需實際研究佐證。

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
| HK-67328 | PEMAZYRE TABLETS 13.5MG | 單一成分 | INNOVENT BIOLOGICS (HK) LIMITED | 有效 |
| HK-67329 | PEMAZYRE TABLETS 4.5MG | 單一成分 | INNOVENT BIOLOGICS (HK) LIMITED | 有效 |
| HK-67330 | PEMAZYRE TABLETS 9MG | 單一成分 | INNOVENT BIOLOGICS (HK) LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證均由 Innovent Biologics (HK) Limited 持有，皆為單方製劑。

<!-- review:begin hk-lic-20261201s-pemigatinib-2 -->

> **查核更正（2026-12-01）**：原文為「三張許可證均由 Innovent Biologics (HK) Limited 持有，皆為單方製劑，狀態有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-pemigatinib-2 -->

---

<!-- review:begin hk-lf-20261225-pemigatinib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Pemigatinib 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | Pemigatinib | 3 |
| 註冊證持有商 | INNOVENT BIOLOGICS (HK) LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-pemigatinib-1 -->

## 細胞毒性

Pemigatinib 為抗腫瘤的標靶藥物（FGFR 抑制劑），非傳統細胞毒性化療藥物。

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（FGFR 激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單 |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | 請參考原廠仿單 |
| 處置防護 | 請參考原廠仿單 |

請參考原廠仿單的警語與注意事項。

---

## 安全性考量

- **藥物交互作用**：已查詢到 50 筆交互作用，以下列出部分主要項目：
  - **嚴重 (Major)**：Aprepitant、Dexamethasone、Clarithromycin、Cobicistat、Lumacaftor、Chloramphenicol、Erythromycin、Ketoconazole、Fluconazole
  - **中度 (Moderate)**：Cimetidine、Metreleptin、Clotrimazole、Glycerol phenylbutyrate、Troglitazone、Deferasirox、Ivacaftor、Zafirlukast、Griseofulvin、Elagolix、Osilodrostat

  多數嚴重交互作用涉及 CYP3A4 抑制劑或誘導劑，併用時需特別留意。

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測的新適應症（多發性內分泌腫瘤）目前沒有任何臨床試驗或文獻支持，證據等級僅為 L5。
- FGFR 抑制與 MEN 的致病機轉（MEN1、RET）之間缺乏已知的直接連結，高 TxGNN 分數來自 TxGNN 模型（深度學習），可能只反映模型從相關疾病間學到的相似性，並非生物學證據。

**若要推進需要：**
- 補齊 Pemigatinib 的作用機轉資料與香港核准適應症
- 取得香港仿單的警語與禁忌症資料
- 進行 FGFR 路徑與 MEN 相關的機轉文獻回顧或前臨床研究
- 若機轉獲得支持，再評估是否設計早期臨床試驗

---

**補充說明：** 其他排名較前的預測（閉經、HER2 陽性乳癌、巨細胞病毒感染、肌萎縮性脊隨側索硬化症等）同樣缺乏臨床試驗證據，皆為 L5 與 Hold。其中 HER2 陽性乳癌因 FGFR 訊號與 HER2 標靶治療抗藥性有關，具有相對合理的生物學假說，但目前僅有一篇一般性激酶抑制劑綜述（Roskoski, *Pharmacol Res*, 2021, [PMID 33513356](https://pubmed.ncbi.nlm.nih.gov/33513356/)），並無該適應症的直接證據。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Pemazyre (pemigatinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9e1f2222-1d89-4e63-989c-ccebe2ab1eb4) |
| 2026-12-01 | 「已有 3 張有效許可證」→ 指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「三張…狀態有效」→「上表所列…皆為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

