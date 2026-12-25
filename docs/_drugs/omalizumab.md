---
layout: default
title: Omalizumab
parent: 僅模型預測 (L5)
nav_order: 644
evidence_level: L5
indication_count: 9
monitor_inn: "OMALIZUMAB"
predicted_indications: ["bronchitis", "atopic eczema", "dermatitis", "bronchial neoplasm (disease)", "acne keloid", "acrodermatitis chronica atrophicans", "hydroa vacciniforme, familial", "neonatal dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease"]
last_modified_at: 2026-11-24
description: "Omalizumab：預測新適應症為支氣管炎 (bronchitis)（證據等級 L5）。香港藥劑製品註冊：8 張（有效 8 張）"
---

# Omalizumab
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

## Omalizumab: 支氣管炎 (bronchitis)
{: .text-alpha }

## 一句話總結

Omalizumab 是一種針對免疫球蛋白 E (IgE) 的人源化單株抗體。
TxGNN 模型預測它可能對**支氣管炎 (bronchitis)** 有效，但目前沒有已發表的研究直接支持 omalizumab 用於支氣管炎，證據等級為 **L5**。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 支氣管炎 (bronchitis) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 8 張／共 8 張） |
| 許可證數 | 8 張（有效 8 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

Omalizumab 與游離 IgE 結合，降低其濃度，並減少 FcεRI 在肥大細胞與嗜鹼性球上的表現，進而減輕過敏性氣道發炎。根據美國 FDA 核准的 Omalizumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「氣喘、伴有鼻息肉的慢性鼻竇炎及IgE介導的食物過敏：Omalizumab產品可抑制IgE與肥大細胞、嗜鹼性球及樹突細胞表面的高親和力IgE受體（FcεRI）結合，導致這些細胞上的FcεRI下調。在過敏性氣喘患者中，使用omalizumab產品治療可抑制IgE介導的發炎反應，證據為血液及組織中的嗜酸性球減少，以及包括IL-4、IL-5及IL-13在內的發炎介質減少。」英文原文："Asthma, Chronic Rhinosinusitis with Nasal Polyps, and IgE-Mediated Food Allergy Omalizumab products inhibit the binding of IgE to the high-affinity IgE receptor (FcεRI) on the surface of mast cells, basophils, and dendritic cells, resulting in FcεRI down-regulation on these cells. In allergic asthmatics, treatment with omalizumab products inhibit IgE-mediated inflammation, as evidenced by reduced blood and tissue eosinophils and reduced inflammatory mediators, including IL-4, IL-5, and IL-13."（[DailyMed: Omlyclo (omalizumab-igec) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dbd8709f-1636-45d9-ba94-5a3bc5f22f84)，版本日期 2026-10-06；查閱日期 2026-11-19）。

支氣管炎並不是以 IgE 為主導的獨立疾病，機轉上的連結相當間接。模型給出的高分，較可能反映疾病之間在模型中的相近性，而不是直接的臨床證據。

目前唯一與支氣管炎相關的試驗規模很小，且研究對象並未明確界定為支氣管炎病人，因此不足以支持這項預測。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02049294](https://clinicaltrials.gov/study/NCT02049294) | Phase 2/3 | 完成 | 11 | 安慰劑對照試驗，探討 omalizumab 對持續性嗜酸性球支氣管炎合併氣喘病人的減少類固醇用量效果。樣本數極小，且發表結果顯示 omalizumab 的效果可能不足 |
| [NCT02477332](https://clinicaltrials.gov/study/NCT02477332) | Phase 2 | 完成 | 382 | 針對慢性自發性蕁麻疹的劑量探索研究，與支氣管炎關聯薄弱 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [16222080](https://pubmed.ncbi.nlm.nih.gov/16222080/) | 2005 | Review | Clin Rev Allergy Immunol | 回顧 omalizumab 的核准與上市後經驗，主要針對過敏性氣喘 |
| [30196731](https://pubmed.ncbi.nlm.nih.gov/30196731/) | 2018 | Review | Expert Opin Pharmacother | 討論吸菸相關氣道疾病（含慢性支氣管炎）對氣喘病人的影響，並非 omalizumab 專門研究 |
| [21121874](https://pubmed.ncbi.nlm.nih.gov/21121874/) | 2011 | Cohort | Curr Med Res Opin | 兒童過敏性氣喘使用 omalizumab 的安全性合併分析 |
| [31478531](https://pubmed.ncbi.nlm.nih.gov/31478531/) | 2019 | Case report | J Investig Allergol Clin Immunol | 支氣管熱成形術後發生塑型性支氣管炎的罕見病例 |
| [26466493](https://pubmed.ncbi.nlm.nih.gov/26466493/) | 2015 | Review | Masui | 氣喘或慢性支氣管炎病人的術前管理 |
| [17663923](https://pubmed.ncbi.nlm.nih.gov/17663923/) | 2007 | Review | Allergol Immunopathol | 單株抗體在兒科預防與治療的應用概述 |

<!-- review:begin hk-lt-20261225-omalizumab-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Omalizumab 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT07816328](https://clinicaltrials.gov/study/NCT07816328) | Investigation of a Remibrutinib- and Omalizumab-based Treatment Algorithm in Adult Patients With Chronic Spontaneous Urticaria Inadequately Controlled… | Phase 3 | Recruiting | 382 | Novartis Investigative Site | 2026-09-21 – 2028-05-24 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-omalizumab-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68678 | XOLAIR SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 150MG/ML | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-68676 | XOLAIR SOLUTION FOR INJECTION IN PRE-FILLED PEN 150MG/ML | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-65301 | XOLAIR SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 150MG/ML | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-68679 | XOLAIR SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 300MG/2ML | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-68680 | XOLAIR SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 75MG/0.5ML | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |

上表列出其中 5 張（共 8 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-omalizumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Omalizumab 在資料中有 8 項註冊，其中 8 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | omalizumab | 7 |
| 有效成分組合（註冊名單原文） | -; omalizumab | 1 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 8 |
| 製劑類別 | 單一成分 | 8 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 8 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-omalizumab-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 8 筆。其中 Omacetaxine mepesuccinate 為中度 (Moderate) 交互作用；鋅鹽類（硫酸鋅、醋酸鋅、葡萄糖酸鋅、氯化鋅）、紫錐花 (Echinacea) 與維生素 E 為輕度 (Minor)。另有一筆為藥理資料，標的為免疫球蛋白重鏈恆定區 ε (IGHE)，即 IgE。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有已發表研究支持 omalizumab 用於支氣管炎，現有試驗與文獻皆屬間接相關，因此證據等級為 L5。TxGNN 的高分不能取代臨床證據。

**若要推進需要：**
- 針對明確定義之支氣管炎族群（例如嗜酸性球支氣管炎）的對照試驗
- 作用機轉資料，以及支氣管炎中 IgE 角色的相關佐證
- 取得香港原廠仿單，完成警語與禁忌症的安全性審查

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Omlyclo (omalizumab-igec) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dbd8709f-1636-45d9-ba94-5a3bc5f22f84) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 8 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

