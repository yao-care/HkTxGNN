---
layout: default
title: Vildagliptin
parent: 僅模型預測 (L5)
nav_order: 935
evidence_level: L5
indication_count: 9
monitor_inn: "VILDAGLIPTIN"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
last_modified_at: 2026-12-15
description: "Vildagliptin：預測新適應症為局部僵硬肢症候群 (Focal Stiff Limb Syndrome)（證據等級 L5）。原適應症：第 2 型糖尿病"
---

# Vildagliptin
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

## Vildagliptin：從第 2 型糖尿病到局部僵硬肢症候群
{: .text-alpha }

## 一句話總結

Vildagliptin 是一種 DPP-4 抑制劑，知識圖譜中記錄的原適應症為第 2 型糖尿病。
TxGNN 模型預測它可能對**局部僵硬肢症候群 (Focal Stiff Limb Syndrome)** 有效，
但目前**沒有任何臨床試驗或直接相關文獻**支持這個預測，僅屬模型推論。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 第 2 型糖尿病（知識圖譜中記錄的關聯；本次整理的香港許可證資料未載明核准適應症文字） |
| 預測新適應症 | 局部僵硬肢症候群 (Focal Stiff Limb Syndrome) |
| TxGNN 預測分數 | 0.9988 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 22 張／共 22 張） |
| 許可證數 | 22 張（有效 22 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Vildagliptin 作用機轉（非官方翻譯）：「二肽基肽酶 IV 抑制劑」。英文原文："Dipeptidyl peptidase IV inhibitor"（[ChEMBL CHEMBL142703 (vildagliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL142703)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Vildagliptin 屬於 DPP-4（二肽基肽酶-4）抑制劑，藥理資料顯示其作用標的包括 DPP4、DPP8、DPP9 與 TRPV4。此類藥物主要透過增強腸促胰島素活性，改善血糖控制。

局部僵硬肢症候群屬於僵人症候群譜系，病理多與自體免疫及中樞神經抑制性（GABA 能）功能異常有關。本次整理的資料中，沒有任何文獻或試驗說明 DPP-4 抑制與此病理之間的關聯，因此**無法建立機轉連結**。

此預測的分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。排名第 2 的經典僵人症候群分數完全相同（0.9988），顯示模型可能將兩者視為相近的疾病，而非各自獨立的證據。一個純屬推測的角度是：僵人症候群常伴隨抗 GAD 自體免疫及糖尿病，但這並未獲得任何 Vildagliptin 相關研究支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-vildagliptin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Vildagliptin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01528254](https://clinicaltrials.gov/study/NCT01528254) | VERIFY:A Study to Compare Combination Regimen With Vildagliptin & Metformin Versus Metformin in Treatment-naïve Patients With Type 2 Diabetes Mellitus | Phase 4 | Completed | 2004 | Novartis Investigative Site | 2012-03-30 – 2019-04-04 |
| [NCT01766778](https://clinicaltrials.gov/study/NCT01766778) | Early add-on Vildagliptin in Patients With Type 2 Diabetes Inadequately Controlled by Metformin | Phase 4 | Completed | 117 | Novartis Investigative Site | 2013-05-13 – 2015-10-22 |
| [NCT05102149](https://clinicaltrials.gov/study/NCT05102149) | Study to Evaluate the Safety and Efficacy of PB-201 in Treatment-naive Patients With Type 2 Diabetes Mellitus | Phase 3 | Unknown | 672 | The Chinese University of Hong Kong, Prince of Wales Hospital · The University of Hong Kong, Queen Mary Hospital | 2021-09-30 – 2025-04 |
| [NCT01224366](https://clinicaltrials.gov/study/NCT01224366) | Efficacy and Safety of Vildagliptin as add-on Therapy to Insulin in Patients With Type 2 Diabetes Mellitus | Phase 3 | Completed | 448 | Novartis Investigative Site #1 · Novartis Investigative Site #2 | 2010-09 – 2011-10 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-vildagliptin-1 -->

## 香港上市資訊

本藥於香港的許可證包括單一成分製劑與 GALVUS MET 等與 metformin 的複方（張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表）。以下列出 5 張主要許可證（許可證資料未載明核准適應症文字及劑型）：

<!-- review:begin hk-lic-20261117-vildagliptin-1 -->

> **查核更正（2026-11-24）**：原文為「本藥於香港共有 19 張有效許可證，均為單一成分登記」。已更正：衞生署藥物辦公室註冊藥劑製品名單（2026-11-13 版）另有 HK-69180 屬於本藥的現行註冊（2026-03 版名單之後新增），原本沒有收進本頁資料（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261117-vildagliptin-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-57309 | GALVUS TAB 50MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-63165 | GALVUS TABLET 50MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-68953 | VILDAGLIPTIN TABLETS 50MG | 單一成分 | CHEMILL PHARMA LIMITED | 有效 |
| HK-68157 | VILDAGLIPTINA PENTAFARMA CAPSULES 50MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-68118 | VILDAGUS TABLETS 50MG | 單一成分 | APT PHARMA LIMITED | 有效 |

上表列出其中 5 張（共 22 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-vildagliptin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Vildagliptin 在資料中有 22 項註冊，其中 22 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | vildagliptin | 11 |
| 有效成分組合（註冊名單原文） | metformin hydrochloride; vildagliptin | 11 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 11 |
| 註冊證持有商 | APT PHARMA LIMITED | 2 |
| 註冊證持有商 | STADA PHARMACEUTICALS (ASIA) LIMITED | 2 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 1 |
| 註冊證持有商 | TRENTON-BOMA LTD | 1 |
| 註冊證持有商 | 其餘 5 項 | 5 |
| 製劑類別 | 單一成分 | 11 |
| 製劑類別 | 複方 | 11 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 22 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-vildagliptin-1 -->

## 安全性考量

- **藥物作用標的／交互作用資料**：藥理資料顯示 Vildagliptin 作用於 DPP4、DPP8、DPP9 與 TRPV4，此為標的結合資訊，並非具臨床分級的藥物交互作用。

其餘警語與禁忌症資料不足，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型分數，沒有任何臨床試驗或針對此疾病的文獻，證據等級為 L5，且機轉上缺乏合理連結。
- 同批預測的其他疾病（如脂肪營養不良各亞型、胰臟發育不全）也有相近的高分，這些分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據或真實療效訊號。

**若要推進需要：**
- 取得 Vildagliptin 的作用機轉資料，並評估與僵人症候群譜系病理的關聯
- 進行系統性文獻檢索，確認是否有任何 DPP-4 抑制劑用於此類疾病的研究或病例
- 取得香港衛生署仿單，補齊警語與禁忌症資料
- 在有任何前臨床或病例層級證據之前，不建議投入臨床開發

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「本藥於香港共有 19 張有效許可證，均為單一成分登記」→「本藥於香港的許可證包括單一成分製劑與 GALVUS MET 」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL142703 (vildagliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL142703) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 22 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

