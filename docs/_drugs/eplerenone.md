---
layout: default
title: Eplerenone
parent: 僅模型預測 (L5)
nav_order: 329
evidence_level: L5
indication_count: 4
monitor_inn: "EPLERENONE"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "Braddock syndrome"]
last_modified_at: 2026-11-24
description: "Eplerenone：預測新適應症為肺高壓 (pulmonary hypertension with unclear multifactorial mechanism)（證據等級 L5）。香港藥劑製品註冊：8 張（有效 8 張）"
---

# Eplerenone
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Eplerenone: 肺高壓 (pulmonary hypertension with unclear multifactorial mechanism)
{: .text-alpha }

## 一句話總結

Eplerenone 是一種選擇性鹽皮質素受體拮抗劑，在知識圖譜中記錄的原適應症為高血壓。
TxGNN 模型預測它可能對**肺高壓（因肺疾病和/或缺氧所致，pulmonary hypertension owing to lung disease and/or hypoxia）**有效。
目前**無臨床試驗登記**，僅有 **13 篇間接文獻**（多為動物或細胞研究），且沒有任何一篇直接以此疾病的患者為研究對象。

> 說明：本報告以排名第 2 的預測（有文獻者）為主軸。排名第 1（機轉不明的肺高壓）、第 3（惡性高血壓腎病）與第 4（Braddock 症候群）均無任何臨床試驗或文獻，於文末簡述。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 肺高壓 (pulmonary hypertension with unclear multifactorial mechanism) |
| TxGNN 預測分數 | 0.9950 |
| 證據等級 | L5（無直接研究此疾病的試驗或文獻，僅有模型預測與間接證據） |
| 香港上市 | 上市中（有效許可證 8 張／共 8 張） |
| 許可證數 | 8 張（有效 8 張） |
| 建議決策 | Hold（僅作為研究問題） |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Eplerenone 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Eplerenone 與礦物皮質素受體結合，並阻斷醛固酮（aldosterone）的結合，醛固酮為腎素-血管收縮素-醛固酮系統（RAAS）的組成部分。醛固酮的合成主要發生於腎上腺，受多種因子調節，包括血管收縮素 II 及非 RAAS 介質，例如促腎上腺皮質激素（ACTH）及鉀。」英文原文："Eplerenone binds to the mineralocorticoid receptor and blocks the binding of aldosterone, a component of the renin-angiotensin-aldosterone-system (RAAS). Aldosterone synthesis, which occurs primarily in the adrenal gland, is modulated by multiple factors, including angiotensin II and non-RAAS mediators such as adrenocorticotropic hormone (ACTH) and potassium."（[DailyMed: Inspra (eplerenone) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a52bedc-8e2c-4116-a296-a87770676b4a)，版本日期 2025-06-23；查閱日期 2026-11-19）。已知 Eplerenone 屬於選擇性鹽皮質素受體（MR）拮抗劑，可阻斷醛固酮等配體對 MR 的活化。

文獻顯示，MR 活化與缺氧相關的組織損傷與纖維化有關。例如，慢性間歇性缺氧可透過 MR 活化造成大鼠腎臟纖維化（PMID 35346763）；缺氧可刺激肺動脈內皮細胞合成醛固酮並促進肺血管纖維化（PMID 25001622）。在肺動脈高壓的大鼠模型中，Eplerenone 減輕肺血管重塑（PMID 29499691），MR 拮抗劑也改善已形成疾病的心室交互依賴（PMID 35043674）。

不過這些證據都是動物或細胞層級，或是針對全身性高血壓與睡眠呼吸中止症，並非肺疾病相關肺高壓患者的研究。因此「缺氧—MR—血管重塑」的推論目前僅是合理假說，尚未獲得臨床驗證。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下為與此預測最相關的文獻（無直接研究此疾病的人體試驗）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [27230560](https://pubmed.ncbi.nlm.nih.gov/27230560/) | 2016 | 臨床研究（間接） | Pol Arch Med Wewn | 評估 Eplerenone 對頑固性高血壓患者睡眠呼吸中止嚴重度與動脈硬化的影響 |
| [33650207](https://pubmed.ncbi.nlm.nih.gov/33650207/) | 2021 | 臨床研究（間接） | Acta Ophthalmol | MRA 對慢性中心性漿液性脈絡視網膜病變患者運動時脈絡膜血流的影響 |
| [41483355](https://pubmed.ncbi.nlm.nih.gov/41483355/) | 2026 | 回顧／評論 | Curr Hypertens Rep | 探討醛固酮阻斷於睡眠呼吸中止相關高血壓的角色 |
| [15199296](https://pubmed.ncbi.nlm.nih.gov/15199296/) | 2004 | 回顧 | Curr Opin Nephrol Hypertens | 糖皮質素介導的 MR 活化與高血壓 |
| [29499691](https://pubmed.ncbi.nlm.nih.gov/29499691/) | 2018 | 動物研究 | BMC Pulm Med | Eplerenone 減輕肺動脈高壓的肺血管重塑，對右心室重塑作用較小 |
| [35043674](https://pubmed.ncbi.nlm.nih.gov/35043674/) | 2022 | 動物研究 | Am J Physiol Lung Cell Mol Physiol | MRA 治療已形成的肺動脈高壓，改善心室交互依賴（SU5416-缺氧大鼠） |
| [25001622](https://pubmed.ncbi.nlm.nih.gov/25001622/) | 2014 | 基礎研究 | Circulation | 缺氧上調 StAR，促進肺動脈內皮細胞醛固酮合成與肺血管纖維化 |
| [27006450](https://pubmed.ncbi.nlm.nih.gov/27006450/) | 2016 | 基礎研究 | FASEB J | 醛固酮經 Raptor 訊號促進肺動脈平滑肌細胞異常存活 |
| [35568141](https://pubmed.ncbi.nlm.nih.gov/35568141/) | 2022 | 動物研究 | Cardiovasc Pathol | Eplerenone 改善慢性間歇性缺氧大鼠的心房重塑 |
| [35346763](https://pubmed.ncbi.nlm.nih.gov/35346763/) | 2022 | 動物研究 | Exp Gerontol | 慢性間歇性缺氧經 MR 活化誘發腎纖維化 |

<!-- review:begin hk-lt-20261225-eplerenone-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Eplerenone 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00232180](https://clinicaltrials.gov/study/NCT00232180) | A Comparison Of Outcomes In Patients In New York Heart Association (NYHA) Class II Heart Failure When Treated With Eplerenone Or Placebo In Addition T… | Phase 3 | Completed | 2743 | Pfizer Investigational Site | 2006-03 – 2012-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-eplerenone-1 -->

## 香港上市資訊

本地許可證資料未附核准適應症文字。

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-53031 | INSPRA TAB 25MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-53030 | INSPRA TAB 50MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-66394 | EPEFLO 25 TABLETS 25MG | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |
| HK-66395 | EPEFLO 50 TABLETS 50MG | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |
| HK-67563 | EPLERENONA PENTAFARMA TABLETS 25MG | 單一成分 | TRENTON-BOMA LTD | 有效 |

上表列出其中 5 張（共 8 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-eplerenone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Eplerenone 在資料中有 8 項註冊，其中 8 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | eplerenone | 8 |
| 註冊證持有商 | TRENTON-BOMA LTD | 2 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 2 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 2 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 2 |
| 製劑類別 | 單一成分 | 8 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 8 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-eplerenone-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關係**（非仿單文字）：肝病、膽囊疾病、糖尿病腎病變、腎功能不全。
- **藥物交互作用**（共 100 筆，以下為部分重度交互作用）：
  - 重度：Aprepitant、Clarithromycin、Clotrimazole、氯化鉀、檸檬酸鉀、碳酸氫鉀
  - 中度：多種皮質類固醇（Hydrocortisone、Dexamethasone、Prednisone 等）、SGLT2 抑制劑（Canagliflozin、Dapagliflozin、Empagliflozin）、Bupropion、Acetylsalicylic acid 等
- 與鉀補充劑併用及腎功能不全情境須特別留意高血鉀風險。

仿單的警語與禁忌資料尚未取得，請參考原廠仿單。

## 結論與下一步

**決策：Hold（研究問題）**

**理由：**
- 雖然 TxGNN 分數很高（0.9950），但沒有任何臨床試驗，文獻也多為動物或細胞研究，無直接研究肺疾病／缺氧相關肺高壓患者的證據，因此證據等級為 L5。
- 機轉假說（缺氧—MR—肺血管重塑）有基礎研究支持，值得進一步探索，但尚不足以推進臨床應用。

**若要推進需要：**
- 取得 DrugBank 作用機轉資料與香港仿單的警語、禁忌資料
- 針對此疾病的患者族群進行小規模探索性臨床試驗（含血鉀與腎功能監測計畫）
- 評估與 CYP3A4 抑制劑及鉀補充劑等併用的風險

## 其他預測適應症（皆為 L5，建議 Hold）

| 預測疾病 | TxGNN 分數 | 說明 |
|---------|-----------|------|
| 機轉不明的多因素肺高壓 | 0.9950 | 無試驗或文獻；MR 在血管重塑與纖維化的角色僅為理論推測 |
| 惡性高血壓腎病 | 0.9950 | 無專屬試驗或文獻；急重症情境需另行評估高血鉀與 CYP3A4 交互作用風險 |
| Braddock 症候群 | 0.9934 | 無試驗、文獻或明確機轉依據，分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病間學到的相似性，並非生物學證據，不建議採取進一步行動 |

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Inspra (eplerenone) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a52bedc-8e2c-4116-a296-a87770676b4a) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 8 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

