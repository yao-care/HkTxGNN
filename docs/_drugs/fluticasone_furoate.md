---
layout: default
title: Fluticasone Furoate
parent: 僅模型預測 (L5)
nav_order: 396
evidence_level: L5
indication_count: 7
monitor_inn: "FLUTICASONE FUROATE"
predicted_indications: ["atopic eczema", "bronchitis", "2-hydroxyethyl methacrylate sensitization", "dermatitis, atopic", "contact dermatitis", "occupational dermatitis", "phototoxic dermatitis"]
last_modified_at: 2026-11-24
description: "Fluticasone Furoate：預測新適應症為異位性皮膚炎 (Atopic Eczema)（證據等級 L5）。原適應症：氣喘、過敏性氣喘、過敏性鼻炎、血管運動性鼻炎"
---

# Fluticasone Furoate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## Fluticasone Furoate：從氣喘與過敏性鼻炎到異位性皮膚炎
{: .text-alpha }

## 一句話總結

Fluticasone furoate 是一種吸入及鼻用皮質類固醇，知識圖譜記錄的使用方向為氣喘與過敏性鼻炎。
TxGNN 模型預測它可能對**異位性皮膚炎 (Atopic Eczema)** 有效，但目前**沒有臨床試驗**，也沒有直接研究此藥用於該疾病的文獻，僅有 2 篇間接相關文獻，屬於模型預測階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 氣喘、過敏性氣喘、過敏性鼻炎、血管運動性鼻炎（知識圖譜記錄；香港許可證資料未載明適應症文字） |
| 預測新適應症 | 異位性皮膚炎 (Atopic Eczema) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fluticasone Furoate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Fluticasone furoate是一種具有抗炎活性的合成三氟化皮質類固醇。體外研究顯示，fluticasone furoate對人類糖皮質激素受體的結合親和力約為dexamethasone的29.9倍，及fluticasone propionate的1.7倍。」英文原文："Fluticasone furoate is a synthetic trifluorinated corticosteroid with anti-inflammatory activity. Fluticasone furoate has been shown in vitro to exhibit a binding affinity for the human glucocorticoid receptor that is approximately 29.9 times that of dexamethasone and 1.7 times that of fluticasone propionate."（[DailyMed: Fluticasone Furoate Ellipta (fluticasone furoate) prescribing information, Prasco Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d3e797fc-2636-49a0-b89e-5246b18ee440)，版本日期 2025-03-06；查閱日期 2026-11-19）。根據已知資訊，fluticasone furoate 屬於高效價糖皮質激素（皮質類固醇），具抗發炎與免疫抑制作用。在氣喘與過敏性鼻炎中，它透過降低氣道與鼻腔的過敏性發炎發揮作用。

局部皮質類固醇是異位性皮膚炎的標準治療之一，因此在藥物類別層面，預測有一定合理性。過敏性鼻炎、氣喘與異位性皮膚炎常同時出現，同屬過敏性疾病。

不過，香港上市的劑型為鼻用噴劑與吸入劑，資料中沒有皮膚外用劑型，也沒有此藥用於皮膚炎的試驗。TxGNN 的高分是計算預測，不等同臨床證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列兩篇文獻僅間接相關，未測試此藥用於異位性皮膚炎，因此證據等級定為 L5。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [19571596](https://pubmed.ncbi.nlm.nih.gov/19571596/) | 2009 | Review | Neuroimmunomodulation | 探討鼻用皮質類固醇對下視丘-腦下垂體-腎上腺軸的抑制及其評估方法，提及過敏性鼻炎常與氣喘、異位性皮膚炎並存 |
| [40066386](https://pubmed.ncbi.nlm.nih.gov/40066386/) | 2025 | Case report | Indian J Otolaryngol Head Neck Surg | 自體免疫背景患者接受過敏原免疫治療的個案報告，與此藥無直接關聯 |

<!-- review:begin hk-lt-20261225-fluticasone_furoate-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Fluticasone Furoate 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02164513](https://clinicaltrials.gov/study/NCT02164513) | A Study Comparing the Efficacy, Safety and Tolerability of Fixed Dose Combination (FDC) of FF/UMEC/VI With the FDC of FF/VI and UMEC/VI; Administered… | Phase 3 | Completed | 10355 | GSK Investigational Site | 2014-06-30 – 2017-07-17 |
| [NCT00268216](https://clinicaltrials.gov/study/NCT00268216) | Survival Of Subjects With Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 6228 | GSK Investigational Site | 2000-09 – 2005-11 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-fluticasone_furoate-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68739 | FLUTICASONE FUROATE NITTO NASAL SPRAY 27.5MCG/SPRAY | 單一成分 | PRIMAL CHEMICAL CO LTD | 有效 |
| HK-56691 | AVAMYS NASAL SPRAY 27.5MCG/SPRAY | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-62693 | RELVAR ELLIPTA INHALATION POWDER, PRE-DISPENSED 100MCG/25MCG | 複方 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-62694 | RELVAR ELLIPTA INHALATION POWDER, PRE-DISPENSED 200MCG/25MCG | 複方 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-67942 | TRELEGY ELLIPTA INHALATION POWDER, PRE-DISPENSED 200MCG/62.5MCG/25MCG | 複方 | GLAXOSMITHKLINE LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

另有 1 張許可證（HK-65911，TRELEGY ELLIPTA 100MCG/62.5MCG/25MCG）未列於上表。

<!-- review:begin hk-lf-20261225-fluticasone_furoate-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Fluticasone Furoate 在資料中有 6 項註冊，其中 6 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | fluticasone furoate | 2 |
| 有效成分組合（註冊名單原文） | fluticasone furoate; vilanterol (as trifenatate) | 2 |
| 有效成分組合（註冊名單原文） | fluticasone furoate; umeclidinium (as bromide); vilanterol (as trifenatate) | 2 |
| 註冊證持有商 | GLAXOSMITHKLINE LIMITED | 5 |
| 註冊證持有商 | PRIMAL CHEMICAL CO LTD | 1 |
| 製劑類別 | 複方 | 4 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-fluticasone_furoate-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單內容）：麻疹、單純疱疹病毒角膜炎、腎上腺皮質功能不全、艾迪生氏病、水痘帶狀疱疹感染、黴菌感染、皮癬菌病、肺結核、高眼壓、青光眼、寄生蟲感染、一般感染性疾病、下呼吸道疾病、副鼻竇疾病、鼻腔疾病、上呼吸道疾病、腎上腺功能亢進、庫欣氏症候群。
- 相關文獻（PMID 19571596）提示，鼻用皮質類固醇可能與腎上腺抑制有關，長期或高劑量使用時值得留意。

其他安全性資訊（警語、禁忌症、藥物交互作用）請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前只有模型預測與間接文獻，沒有直接研究此藥用於異位性皮膚炎的試驗或文獻。
- 香港上市劑型為鼻用與吸入劑，缺乏皮膚外用劑型，路徑相容性尚未確認。

**若要推進需要：**
- 補充作用機轉資料與香港仿單的警語及禁忌症。
- 搜尋並評估此藥用於異位性皮膚炎的直接臨床或前臨床研究。
- 確認給藥途徑與劑型是否適用於皮膚疾病，並評估長期皮膚使用的全身性安全性。
- 將「atopic eczema」與「dermatitis, atopic」兩筆重複預測合併，避免重複計算。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Fluticasone Furoate Ellipta (fluticasone furoate) prescribing information, Prasco Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d3e797fc-2636-49a0-b89e-5246b18ee440) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

