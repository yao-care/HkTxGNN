---
layout: default
title: Romiplostim
parent: 僅模型預測 (L5)
nav_order: 784
evidence_level: L5
indication_count: 10
monitor_inn: "ROMIPLOSTIM"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "fetal and neonatal alloimmune thrombocytopenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "platelet-type bleeding disorder", "autosomal dominant macrothrombocytopenia", "Ehlers-Danlos syndrome, fibronectinemic type"]
last_modified_at: 2026-11-24
description: "Romiplostim：預測新適應症為原發性血小板釋放障礙 (primary release disorder of platelets)（證據等級 L5）。原適應症：香港許可證未載明核准適應症"
---

# Romiplostim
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

## Romiplostim：從免疫性血小板低下症到原發性血小板釋放障礙
{: .text-alpha }

## 一句話總結

Romiplostim 是一種血小板生成素受體（TPO 受體）促效劑，知識圖譜中記錄的相關用途包括再生不良性貧血與自體免疫性血小板低下症。
TxGNN 模型預測它可能對**原發性血小板釋放障礙 (primary release disorder of platelets)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇**與此疾病並無直接關聯的機轉文獻，證據僅達 L5。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未載明核准適應症；知識圖譜中記錄的相關疾病為特發性再生不良性貧血、再生不良性貧血、自體免疫性血小板低下症 |
| 預測新適應症 | 原發性血小板釋放障礙 (primary release disorder of platelets) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Romiplostim 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Nplate 透過與 TPO 受體結合並使其活化而增加血小板生成，此機轉與內源性 TPO 類似。」英文原文："Nplate increases platelet production through binding and activation of the TPO receptor, a mechanism analogous to endogenous TPO."（[DailyMed: Nplate (romiplostim) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c45f9a58-37c1-4f76-8e36-97d38c577037)，版本日期 2026-06-23；查閱日期 2026-11-19）。依據藥理資料，Romiplostim 作用於血小板生成素受體（基因 MPL, c-Mpl），可刺激巨核細胞成熟並增加血小板生成，主要用於以血小板數量不足為特徵的免疫性血小板低下症。

然而，原發性血小板釋放障礙屬於**血小板功能缺陷**（顆粒分泌或活化受損），問題不在血小板數量。提高血小板數量，預期無法矯正其功能缺陷。

TxGNN 模型（深度學習）對 primary release disorder of platelets（血小板釋放障礙）給出 1.0000 的極高分數，這可能反映模型從相關疾病之間學到的相似性，而非生物學證據。唯一檢索到的文獻探討的是 ITP 自體抗體抑制前血小板形成，並非此疾病特有，因此不宜視為支持證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [25682608](https://pubmed.ncbi.nlm.nih.gov/25682608/) | 2015 | 基礎機轉研究 | Haematologica | ITP 患者的抗血小板自體抗體會抑制巨核細胞的前血小板形成並影響血小板生成（研究對象為 ITP，非本預測疾病） |

<!-- review:begin hk-lt-20261225-romiplostim-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Romiplostim 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT07854561](https://clinicaltrials.gov/study/NCT07854561) | Combination Therapy of Romiplostim and Erythropoiesis-stimulating Agents | Phase 2 | Recruiting | 12 | The Chinese University of Hong Kong | 2026-08-11 – 2027-09-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-romiplostim-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-63777 | ROMIPLATE POWDER FOR SOLUTION FOR INJECTION 250MCG | 單一成分 | DKSH HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-romiplostim-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Romiplostim 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | romiplostim | 1 |
| 註冊證持有商 | DKSH HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-romiplostim-1 -->

## 安全性考量

- **藥物交互作用**：資料庫中記錄與 Carfilzomib 有 Major 等級的交互作用。另有藥理資料顯示 Romiplostim 的作用標的為血小板生成素受體（此為標的資訊，並非交互作用等級）。

其他警語與禁忌症資料不足，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測純屬計算結果，無臨床試驗，也無直接研究此疾病的文獻，證據等級為 L5。
- 此疾病為血小板功能缺陷而非數量不足，TPO 受體促效劑缺乏明確的機轉依據。

**若要推進需要：**
- 取得完整的作用機轉資料與香港仿單的警語、禁忌症與核准適應症
- 釐清此疾病是否存在血小板生成不足的亞群，並進行機轉與病例層級的研究
- 若要探索血小板數量不足的相關疾病（如胎兒與新生兒同種免疫性血小板低下症，目前為 L4 的研究問題），應另行以專屬證據評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Nplate (romiplostim) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c45f9a58-37c1-4f76-8e36-97d38c577037) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

