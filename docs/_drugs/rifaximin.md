---
layout: default
title: Rifaximin
parent: 僅模型預測 (L5)
nav_order: 772
evidence_level: L5
indication_count: 6
monitor_inn: "RIFAXIMIN"
predicted_indications: ["oral candidiasis", "commissural lip fistula", "osteoradionecrosis of the mandible", "burning mouth syndrome", "oral leukoedema", "candidiasis"]
last_modified_at: 2026-11-24
description: "Rifaximin：預測新適應症為口腔念珠菌症 (oral candidiasis)（證據等級 L5）。原適應症：肝腦病變、肝昏迷"
---

# Rifaximin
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

## Rifaximin：從肝腦病變到口腔念珠菌症
{: .text-alpha }

## 一句話總結

Rifaximin 是一種幾乎不被腸道吸收的口服抗菌藥，知識圖譜中記錄的相關用途為肝腦病變與肝昏迷。
TxGNN 模型預測它可能對**口腔念珠菌症 (oral candidiasis)** 有效，但目前**沒有任何臨床試驗**，僅有 **1 篇相關文獻**，且該文獻顯示的訊號反而是使用 rifaximin 可能增加念珠菌感染風險。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 肝腦病變、肝昏迷（知識圖譜中記錄的關聯；香港許可證未提供適應症文字） |
| 預測新適應症 | 口腔念珠菌症 (oral candidiasis) |
| TxGNN 預測分數 | 0.9975 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Rifaximin 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Rifaximin 是一種抗菌藥物。[…] Rifaximin 是 rifampin 的半合成衍生物，其作用方式為與細菌 DNA 依賴性 RNA 聚合酶的 β 次單元結合，阻斷轉錄的其中一個步驟。這會導致細菌蛋白質合成受到抑制，從而抑制細菌生長。」英文原文："Rifaximin is an antibacterial drug. […] Rifaximin is a semi-synthetic derivative of rifampin and acts by binding to the beta-subunit of bacterial DNA-dependent RNA polymerase blocking one of the steps in transcription. This results in inhibition of bacterial protein synthesis and consequently inhibits the growth of bacteria."（[DailyMed: Xifaxan (rifaximin) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7afafa63-3236-4212-9589-045db6b01c0b)，版本日期 2025-08-27；查閱日期 2026-11-19）。已知 rifaximin 是非吸收性的口服抗菌藥，作用集中在腸道，全身暴露極低，並沒有已知的直接抗真菌活性。

從臨床訊號來看，預測並不被支持。唯一相關文獻（PMID 34180023）是一項異體造血幹細胞移植患者的研究，結果指出使用 rifaximin 與對 micafungin 具抗藥性的念珠菌感染增加有關。這提示它可能透過改變腸道菌叢而促進念珠菌過度生長，而不是治療念珠菌。

因此，高 TxGNN 分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病間學到的相似性，而非生物學證據。臨床訊號甚至指向相反方向，有潛在的傷害風險。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [34180023](https://pubmed.ncbi.nlm.nih.gov/34180023/) | 2021 | 世代研究 | Annals of Hematology | 異體造血幹細胞移植患者使用 rifaximin 預防腸道細菌感染，與對 micafungin 具抗藥性的念珠菌感染增加有關 |

此文獻研究的是移植患者的念珠菌感染，並非以 rifaximin 治療口腔念珠菌症，因此不構成直接支持該預測的證據。

<!-- review:begin hk-lt-20261225-rifaximin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Rifaximin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03962283](https://clinicaltrials.gov/study/NCT03962283) | Rifaximin and Misoprostol Combination Therapy for Healing of Small Bowel Ulcers in Aspirin Users | Phase 2/3 | Unknown | 78 | Prince of Wales Hospital | 2019-08-02 – 2023-06-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-rifaximin-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61689 | XIFAXAN TAB 200MG | 單一成分 | CHONG LAP (HK) CO LTD | 有效 |
| HK-64602 | REFERO TABLETS 550MG | 單一成分 | CHONG LAP (HK) CO LTD | 有效 |

<!-- licenses:end -->

上表所列許可證均為單方製劑，持有人為 CHONG LAP (HK) CO LTD。

<!-- review:begin hk-lic-20261201s-rifaximin-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證均為單方製劑，持有人為 CHONG LAP (HK) CO LTD，狀態皆為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-rifaximin-1 -->

<!-- review:begin hk-lf-20261225-rifaximin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Rifaximin 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | rifaximin | 2 |
| 註冊證持有商 | CHONG LAP (HK) CO LTD | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-rifaximin-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：艱難梭菌結腸炎 (Clostridium difficile colitis)、新生兒壞死性腸炎 (perinatal necrotizing enterocolitis)
- **藥物交互作用**：共查詢到 69 項交互作用，其中以下列舉部分：
  - 重度：霍亂活疫苗（Vibrio cholerae CVD 103-HgR strain live antigen）
  - 中度：Warfarin、Cyclosporine、Tolvaptan、Alpelisib、Apalutamide、Cabozantinib、Daclatasvir、Ledipasvir 等

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有臨床試驗，唯一相關文獻顯示 rifaximin 可能與念珠菌感染風險上升有關，與預測方向相反。
- 沒有已知的抗真菌機轉，且研究並未直接探討 rifaximin 治療口腔念珠菌症，故證據等級僅為 L5。

**若要推進需要：**
- 取得 rifaximin 的作用機轉資料，並評估是否有任何抗真菌或黏膜局部作用的依據
- 釐清念珠菌風險訊號是藥物本身造成，還是受到原發疾病嚴重程度的干擾
- 取得香港原廠仿單，確認核准適應症、警語與禁忌症
- 在有直接研究支持前，不建議針對口腔念珠菌症進一步開發

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Xifaxan (rifaximin) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7afafa63-3236-4212-9589-045db6b01c0b) |
| 2026-12-01 | 「兩張…狀態皆有效」→「上表所列均為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

