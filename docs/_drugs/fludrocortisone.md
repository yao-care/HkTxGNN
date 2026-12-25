---
layout: default
title: Fludrocortisone
parent: 僅模型預測 (L5)
nav_order: 384
drugbank_id: DB00687
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Fludrocortisone：預測新適應症為原發性皮膚 T 細胞淋巴瘤 (primary cutaneous T-cell lymphoma)（證據等級 L5）。原適應症：資料未提供"
monitor_inn: "Fludrocortisone"
predicted_indications: ["primary cutaneous T-cell lymphoma", "cystic teratoma", "spinal cord dermoid cyst", "dermoid cyst of ovary", "disease of orbital part of eye adnexa", "eye disease", "disease of orbital region", "exostosis"]
---

# Fludrocortisone
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Fludrocortisone：從腎上腺皮質功能不全相關用途到原發性皮膚 T 細胞淋巴瘤（預測）
{: .text-alpha }

> 註：本資料未提供香港許可證上的原適應症文字，標題中的「原適應症」僅依藥理類別（礦物皮質素）概述，不代表核准適應症。

## 一句話總結

Fludrocortisone 是一種合成的礦物皮質素（兼具部分糖皮質素活性）。
TxGNN 模型預測它可能對**原發性皮膚 T 細胞淋巴瘤 (primary cutaneous T-cell lymphoma)** 有效，但目前**沒有任何臨床試驗或文獻**支持此預測，僅屬模型推論。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未提供（香港許可證未載明適應症文字） |
| 預測新適應症 | 原發性皮膚 T 細胞淋巴瘤 (primary cutaneous T-cell lymphoma) |
| TxGNN 預測分數 | 0.9958 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fludrocortisone 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「皮質類固醇被認為至少部分是藉由控制蛋白質的合成速率而發揮作用。雖然已知在許多情況下皮質類固醇可誘導特定蛋白質的合成，但這些激素的初始作用與最終代謝效應之間的關聯尚未完全闡明。[…] Fludrocortisone acetate 的生理作用與 hydrocortisone 相似。」英文原文："Corticosteroids are thought to act at least in part, by controlling the rate of synthesis of proteins. Although there are a number of instances in which the synthesis of specific proteins is known to be induced by corticosteroids, the links between the initial actions of the hormones and the final metabolic effects have not been completely elucidated. […] The physiologic action of fludrocortisone acetate is similar to that of hydrocortisone."（[DailyMed: fludrocortisone acetate prescribing information, Major Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=933e28ef-05e8-419e-a786-21eab67f33a2)，版本日期 2026-06-24；查閱日期 2026-11-19）。Fludrocortisone 屬於礦物皮質素，並帶有部分糖皮質素活性。糖皮質素具有溶解淋巴細胞的效果，這可能是模型將其與淋巴瘤連結的原因。

不過，fludrocortisone 臨床上並不用於此目的。現有資料中找不到支持的機轉連結。0.9958 的高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據，屬於計算預測，不能視為療效證據。

**其他預測適應症（同樣僅為模型預測）：**

| 預測適應症 | TxGNN 分數 | 證據等級 | 評估 |
|-----------|-----------|---------|------|
| 囊性畸胎瘤 (cystic teratoma) | 0.9920 | L5 | 無機轉依據；分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據 |
| 脊髓皮樣囊腫 (spinal cord dermoid cyst) | 0.9918 | L5 | 先天性病灶，以手術治療，無藥理依據 |
| 卵巢皮樣囊腫 (dermoid cyst of ovary) | 0.9918 | L5 | 良性生殖細胞腫瘤，以手術處理，無佐證 |
| 眼眶附屬器疾病 | 0.9917 | L5 | 分類過於籠統，無法評估 |
| 眼疾病 (eye disease) | 0.9914 | L5 | 有間接證據（見下），需先界定具體適應症 |
| 眼眶區域疾病 | 0.9913 | L5 | 分類籠統，無佐證 |
| 外生骨疣 (exostosis) | 0.9908 | L5 | 無機轉依據；長期皮質類固醇反而與骨質流失相關 |

其中「眼疾病」是唯一有間接證據的預測：
- **青光眼合併低血壓**：fludrocortisone 曾用於原發性開角型青光眼患者的全身性低血壓（PMID 11008895）。其思路是低血壓可能降低視神經灌流，屬血管性而非直接眼部機轉。
- **視網膜退化**：前臨床研究顯示 fludrocortisone 具抗發炎與神經保護特性（PMID 34509498），且有一項針對地圖狀萎縮的 Phase 1B 安全性研究（PMID 36161841）。

## 臨床試驗證據

目前無相關臨床試驗登記（針對首位預測適應症：原發性皮膚 T 細胞淋巴瘤）。

## 文獻證據

針對首位預測適應症，目前無相關文獻。

以下為「眼疾病」預測的相關文獻（精選）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [11008895](https://pubmed.ncbi.nlm.nih.gov/11008895/) | 1999 | 臨床研究 | International Ophthalmology | 評估 fludrocortisone 對青光眼合併全身性低血壓患者的血行動力學影響 |
| [36161841](https://pubmed.ncbi.nlm.nih.gov/36161841/) | 2022 | Phase 1B | BMJ Open Ophthalmology | 玻璃體內注射 fludrocortisone 用於地圖狀萎縮的安全性與耐受性 |
| [34509498](https://pubmed.ncbi.nlm.nih.gov/34509498/) | 2021 | 前臨床 | Experimental Eye Research | 對 Müller 細胞介導的發炎細胞激素表現具抗發炎與神經保護作用 |
| [17998043](https://pubmed.ncbi.nlm.nih.gov/17998043/) | 2007 | Review | Survey of Ophthalmology | 討論青光眼降眼壓以外的療法，包含鹽與 fludrocortisone 避免血壓下降 |
| [23430676](https://pubmed.ncbi.nlm.nih.gov/23430676/) | 2013 | Review | Klin Monatsbl Augenheilkd | 青光眼非降眼壓療法的價值，提及 fludrocortisone |
| [15934882](https://pubmed.ncbi.nlm.nih.gov/15934882/) | 2005 | Review | Expert Opin Pharmacother | 家族性自主神經失調症的藥物治療回顧 |

其餘檢索到的文獻多為自主神經失調、帕金森氏症非運動症狀、自體免疫多腺體症候群或休格倫氏症腎小管酸中毒的報告，僅在其他情境提及 fludrocortisone，與眼疾病的關聯有限。

<!-- review:begin hk-lt-20261225-fludrocortisone-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Fludrocortisone 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT06136650](https://clinicaltrials.gov/study/NCT06136650) | A Study of Opevesostat (MK-5684) Versus Alternative Next-generation Hormonal Agent (NHA) in Metastatic Castration-resistant Prostate Cancer (mCRPC) Po… | Phase 3 | Recruiting | 1314 | Hong Kong Integrated Oncology Centre ( Site 0603) · Queen Mary Hospital ( Site 0602) | 2023-12-18 – 2030-12-02 |
| [NCT06136624](https://clinicaltrials.gov/study/NCT06136624) | Study of Opevesostat (MK-5684) Versus Alternative NHA in mCRPC (MK-5684-003) | Phase 3 | Recruiting | 1310 | Queen Mary Hospital ( Site 0727) · Prince of Wales Hospital ( Site 0730) | 2023-12-31 – 2030-03-29 |
| [NCT07451886](https://clinicaltrials.gov/study/NCT07451886) | Adjunctive Fludrocortisone in Septic Shock | Phase 2 | Recruiting | 32 | North District Hospital · Pamela Youde Nethersole Hospital · Prince of Wales Hospital，另有 2 間 | 2026-04-01 – 2028-07-31 |
| [NCT05440851](https://clinicaltrials.gov/study/NCT05440851) | Platform of Randomized Adaptive Clinical Trials in Critical Illness | N/A | Recruiting | 6250 | Queen Mary Hospital | 2023-04-30 – 2027-03-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-fludrocortisone-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-00036 | FLORINEF TAB 0.1MG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-47276 | PAROTICIN OTIC DROPS | 複方 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-fludrocortisone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Fludrocortisone 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | fludrocortisone acetate | 1 |
| 有效成分組合（註冊名單原文） | fludrocortisone acetate; lignocaine hydrochloride; polymyxin B (as sulfate) | 1 |
| 註冊證持有商 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 1 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-fludrocortisone-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，以下為部分例子：
  - **嚴重 (Major)**：Bupropion
  - **中度 (Moderate)**：
    - 降血糖藥：Acarbose、Albiglutide、Alogliptin、Pioglitazone、Canagliflozin、Dapagliflozin、Empagliflozin、Linagliptin、Chlorpropamide、Dulaglutide
    - 其他：Amphotericin B、Aprepitant、Acetylsalicylic acid（阿斯匹靈）、Bisacodyl、Picosulfuric acid、Clarithromycin、Oxandrolone、Oxymetholone

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 首位預測（皮膚 T 細胞淋巴瘤）僅有模型分數，無試驗、無文獻，也找不到合理機轉，不建議推進。
- 其餘預測中，只有「眼疾病」有間接線索，但分類太籠統，仍屬研究假設階段。

**若要推進需要：**
- 取得香港仿單的警語、禁忌症與核准適應症，以完成安全性篩選
- 補齊 fludrocortisone 的作用機轉資料
- 若要探索眼科方向，須先界定具體適應症（例如青光眼合併低血壓，或地圖狀萎縮），再針對該適應症蒐集證據
- 確認給藥途徑（例如玻璃體內注射與現有口服劑型不同）的可行性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: fludrocortisone acetate prescribing information, Major Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=933e28ef-05e8-419e-a786-21eab67f33a2) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

