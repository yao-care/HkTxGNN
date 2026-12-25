---
layout: default
title: Sotalol
parent: 僅模型預測 (L5)
nav_order: 829
drugbank_id: DB00489
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Sotalol"
predicted_indications: ["sick sinus syndrome 2, autosomal dominant", "Wildervanck syndrome", "sarcoglycanopathy", "stroke disorder", "manic bipolar affective disorder", "macrocephaly, dysmorphic facies, and psychomotor retardation"]
description: "Sotalol：預測新適應症為體染色體顯性病態竇房結症候群第 2 型 (sick sinus syndrome 2, autosomal dominant)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Sotalol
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

## Sotalol: 體染色體顯性病態竇房結症候群第 2 型 (sick sinus syndrome 2, autosomal dominant)
{: .text-alpha }

## 一句話總結

Sotalol 是兼具 β 受體阻斷與第三類抗心律不整作用的藥物，原本用於心房顫動。
TxGNN 模型（深度學習）預測分數最高的新適應症是**體染色體顯性病態竇房結症候群第 2 型 (Sick sinus syndrome 2, autosomal dominant)**，但目前**沒有任何臨床試驗或文獻**支持。此分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據，這個預測更可能是偽陽性。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 體染色體顯性病態竇房結症候群第 2 型 (sick sinus syndrome 2, autosomal dominant) |
| TxGNN 預測分數 | 0.9976 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Sotalol 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Sotalol 兼具 β-腎上腺素受體阻斷（Vaughan Williams 第 II 類）及心臟動作電位時程延長（Vaughan Williams 第 III 類）之抗心律不整特性。Sotalol 的兩種異構物具有相似的第 III 類抗心律不整作用，而幾乎所有 β 阻斷活性均來自 l-異構物。」英文原文："Sotalol has both beta-adrenoreceptor blocking (Vaughan Williams Class II) and cardiac action potential duration prolongation (Vaughan Williams Class III) antiarrhythmic properties. The two isomers of sotalol have similar Class III antiarrhythmic effects, while the l-isomer is responsible for virtually all of the beta-blocking activity."（[DailyMed: Betapace (sotalol hydrochloride) prescribing information, Legacy Pharma USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6a7702f-36c9-45db-b640-453dc324baee)，版本日期 2024-12-16；查閱日期 2026-11-19）。根據已知資訊，Sotalol 是 β 阻斷劑，同時具第三類抗心律不整活性（阻斷鉀通道、延長心肌再極化），其在心房顫動中的療效已被證實。

病態竇房結症候群第 2 型與 HCN4 節律器通道變異有關。從心臟離子通道調節的角度，兩者看似有關聯。然而 Sotalol 會造成心搏過緩並有致心律不整風險，理論上會加重竇房結功能障礙。在沒有節律器的情況下，病態竇房結症候群本來就是 Sotalol 的禁忌症。因此這項預測較可能是偽陽性或安全性警訊，而不是治療機會。

## 臨床試驗證據

針對首位預測適應症，目前無相關臨床試驗登記。

以下為排名第 4 的預測適應症「中風 (stroke disorder)」的相關試驗，僅供參考：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00007605](https://clinicaltrials.gov/study/NCT00007605) | Phase 3 | 完成 | 706 | CSP #399：比較 amiodarone 與 sotalol 維持心房顫動竇性節律的安全性與有效性；主要焦點是節律維持，中風並非已確認的主要終點 |

## 文獻證據

針對首位預測適應症，目前無相關文獻。

以下為其他預測適應症的代表性文獻，僅供參考，且均未直接證明 Sotalol 對這些疾病有治療效益：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [37777295](https://pubmed.ncbi.nlm.nih.gov/37777295/) | 2023 | 指引/回顧 | Am J Cardiol | 說明心房顫動指引中抗心律不整藥物的選擇與如何降低致心律不整風險 |
| [37485722](https://pubmed.ncbi.nlm.nih.gov/37485722/) | 2023 | 世代研究 | Circ Arrhythm Electrophysiol | 比較 dronedarone 與 sotalol 用於初次使用抗心律不整藥物的心房顫動退伍軍人 |
| [25430048](https://pubmed.ncbi.nlm.nih.gov/25430048/) | 2014 | 回顧 | BMJ Clin Evid | 急性心房顫動會增加中風與心衰竭風險，說明節律與心率控制的處置 |
| [39179332](https://pubmed.ncbi.nlm.nih.gov/39179332/) | 2024 | 前臨床 | J Pharmacol Sci | β 阻斷會加強 risperidone 的致尖端扭轉型心律不整作用（安全性警訊，與躁症療效無關） |
| [32124390](https://pubmed.ncbi.nlm.nih.gov/32124390/) | 2020 | 回顧 | Pharmacol Rep | 評估抗精神病藥與心血管藥物之間的有害交互作用 |

<!-- review:begin hk-lt-20261225-sotalol-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Sotalol 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT06096337](https://clinicaltrials.gov/study/NCT06096337) | Pulsed Field Ablation (PFA) vs Anti-Arrhythmic Drug (AAD) Therapy as a First Line Treatment for Persistent Atrial Fibrillation | N/A | Active Not Recruiting | 484 | Queen Mary Hospital · Prince of Wales Hospital | 2023-12-28 – 2028-02-04 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-sotalol-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-42292 | APO-SOTALOL TAB 80MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-55173 | APT-SOTALOL TAB 80MG | 單一成分 | APT PHARMA LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-sotalol-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Sotalol 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | sotalol hydrochloride | 2 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | APT PHARMA LIMITED | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-sotalol-1 -->

## 安全性考量

- **禁忌症（來自知識圖譜，非仿單文字）**：長 QT 症候群（含家族性）、尖端扭轉型心室頻脈、氣喘（含內因性與過敏性）、支氣管疾病、低血鉀、糖尿病與糖尿病酮酸中毒、低血壓、腎功能不全、房室傳導阻滯、病態竇房結症候群（含家族性）、過敏性休克。
- **藥物交互作用**：資料庫共有 100 筆。重要的 Major 等級包括 Epinephrine、Clarithromycin、Picosulfuric acid、Polyethylene glycol (3350 含電解質)。Moderate 等級包括 Famotidine、Cimetidine、Atropine、Morphine、Bupropion 等。
- **與預測適應症相關的特別提醒**：病態竇房結症候群本身就列於禁忌症。與抗精神病藥併用，會有 QT 延長與尖端扭轉型心律不整的加成風險。

正式的警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 首位預測適應症僅有模型預測（L5），沒有試驗或文獻。
- 該疾病本身是 Sotalol 的已知禁忌症，機轉上反而有惡化風險。其餘預測來自 TxGNN 模型（深度學習），分數可能反映模型從相關疾病之間學到的相似性，而非生物學證據，或只是原適應症（心房顫動）的間接延伸。

**若要推進需要：**
- 取得香港衛生署仿單的警語與禁忌資料，完成安全性篩選。
- 補充 Sotalol 詳細的作用機轉資料。
- 針對 HCN4 相關病態竇房結症候群，進行機轉與安全性的前臨床評估，並確認其預測是否為偽陽性。
- 若要評估次要預測（如中風），需有以中風為主要終點的研究，且不能取代抗凝血治療。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Betapace (sotalol hydrochloride) prescribing information, Legacy Pharma USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6a7702f-36c9-45db-b640-453dc324baee) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

