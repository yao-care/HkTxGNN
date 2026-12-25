---
layout: default
title: Adrenaline
parent: 僅模型預測 (L5)
nav_order: 28
evidence_level: L5
indication_count: 3
drugbank_id: DB00668
monitor_inn: "Epinephrine"
predicted_indications: ["obstructive lung disease", "Rienhoff syndrome", "respiratory malformation"]
last_modified_at: 2026-12-22
description: "Adrenaline：預測新適應症為阻塞性肺疾病 (obstructive lung disease)（證據等級 L5）。香港藥劑製品註冊：16 張（有效 16 張）"
---

# Adrenaline
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Adrenaline: 阻塞性肺疾病 (obstructive lung disease)
{: .text-alpha }

## 一句話總結

Adrenaline（腎上腺素）是一種非選擇性 α/β 腎上腺素受體促效劑，在香港已有多張許可證。
TxGNN 模型預測它可能對**阻塞性肺疾病 (obstructive lung disease)** 有效，
目前有 **15 個臨床試驗**和 **20 篇文獻**與這個方向相關，其中包含氣喘與細支氣管炎的臨床研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 阻塞性肺疾病 (obstructive lung disease) |
| TxGNN 預測分數 | 0.9971 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 16 張／共 16 張） |
| 許可證數 | 16 張（有效 16 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Adrenaline 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Epinephrine 同時作用於 α 及 β 腎上腺素受體。透過其對 α 腎上腺素受體的作用，epinephrine 可減輕過敏性休克期間所發生的血管擴張及血管通透性增加，此等情況可導致血管內液體容積流失及低血壓。」英文原文："Epinephrine acts on both alpha and beta-adrenergic receptors. Through its action on alpha-adrenergic receptors, epinephrine lessens the vasodilation and increased vascular permeability that occurs during anaphylaxis, which can lead to loss of intravascular fluid volume and hypotension."（[DailyMed: Auvi-Q (epinephrine) prescribing information, kaleo, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6180fb40-7fca-4602-b3da-ce62b8cd2470)，版本日期 2026-11-18；查閱日期 2026-12-22）。根據已知的藥理學，腎上腺素同時活化 β2 受體與 α1 受體：β2 活化使支氣管平滑肌鬆弛而擴張氣道，α1 活化透過血管收縮減輕黏膜水腫。

這兩種作用都與緩解氣道阻塞相符，所以對氣喘和細支氣管炎等阻塞性氣道問題在機轉上合理。吸入型腎上腺素（Primatene Mist）在美國已作為非處方藥，用於間歇性氣喘症狀，因此這個預測有一部分反映的是既有用途。

需要留意的是，在細支氣管炎（並非 COPD 的阻塞性情境）中，證據並不一致，效益有限。

## 臨床試驗證據

以下列出最相關的 10 個試驗（共 15 個）：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT03567473](https://clinicaltrials.gov/study/NCT03567473) | Phase 3 | 完成 | 864 | 吸入腎上腺素加口服 dexamethasone 對比安慰劑，用於嬰兒細支氣管炎，評估 7 天內住院率 |
| [NCT01357642](https://clinicaltrials.gov/study/NCT01357642) | Phase 3 | 完成 | 373 | 腎上腺素 HFA 吸入劑對比安慰劑與 Primatene Mist，氣喘患者 12 週療效與安全性 |
| [NCT01737905](https://clinicaltrials.gov/study/NCT01737905) | Phase 3 | 完成 | 28 | E004 單劑用於 4–11 歲氣喘兒童（安慰劑對照交叉試驗） |
| [NCT01705964](https://clinicaltrials.gov/study/NCT01705964) | Phase 4 | 完成 | 49 | 肌肉注射腎上腺素作為重度兒童氣喘發作的輔助治療 |
| [NCT00817466](https://clinicaltrials.gov/study/NCT00817466) | Phase 4 | 未知 | 500 | 0–12 個月細支氣管炎嬰兒的最佳吸入治療比較（含腎上腺素） |
| [NCT01834820](https://clinicaltrials.gov/study/NCT01834820) | Phase 4 | 完成 | 120 | 腎上腺素、dexamethasone 與高張鹽水用於細支氣管炎的前導性隨機試驗 |
| [NCT00114478](https://clinicaltrials.gov/study/NCT00114478) | 不適用 | 未知 | 600 | 比較腎上腺素與 albuterol 治療細支氣管炎 |
| [NCT03614273](https://clinicaltrials.gov/study/NCT03614273) | 不適用 | 完成 | 60 | 霧化 3% 高張鹽水對比霧化腎上腺素治療細支氣管炎 |
| [NCT00435994](https://clinicaltrials.gov/study/NCT00435994) | 不適用 | 完成 | 59 | 以兩種霧化藥物評估下呼吸道感染嬰兒的氣道阻塞改善 |
| [NCT01025648](https://clinicaltrials.gov/study/NCT01025648) | Phase 1/2 | 提前終止 | 9 | 腎上腺素 HFA-MDI 劑量範圍試驗，因樣本極少無法判讀療效 |

另有數個藥物動力學研究（如 NCT04207840、NCT01188577、NCT01143051），僅支持暴露量與安全性資料，不代表療效。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [33893229](https://pubmed.ncbi.nlm.nih.gov/33893229/) | 2021 | 網絡統合分析 | Pediatrics | 比較急性照護中細支氣管炎各種介入的相對療效 |
| [21678340](https://pubmed.ncbi.nlm.nih.gov/21678340/) | 2011 | 系統性回顧 | Cochrane Database Syst Rev | 腎上腺素用於細支氣管炎，探討支氣管擴張劑的不確定療效 |
| [14974006](https://pubmed.ncbi.nlm.nih.gov/14974006/) | 2004 | 系統性回顧 | Cochrane Database Syst Rev | 腎上腺素用於細支氣管炎的早期回顧 |
| [35953216](https://pubmed.ncbi.nlm.nih.gov/35953216/) | 2022 | 回顧 | Emerg Med Clin North Am | 急診中氣喘與 COPD 急性惡化的評估與處置 |
| [30488718](https://pubmed.ncbi.nlm.nih.gov/30488718/) | 2019 | 回顧 | Expert Rev Respir Med | 外消旋腎上腺素、類固醇、高張鹽水等細支氣管炎治療策略 |
| [21157348](https://pubmed.ncbi.nlm.nih.gov/21157348/) | 2011 | 回顧 | Curr Opin Pediatr | 細支氣管炎處置更新：目前無任何療法確定能改變病程 |
| [16855963](https://pubmed.ncbi.nlm.nih.gov/16855963/) | 2006 | 系統性回顧 | Cochrane Database Syst Rev | 支氣管擴張劑用於細支氣管炎 |
| [11940264](https://pubmed.ncbi.nlm.nih.gov/11940264/) | 2002 | 回顧 | Crit Care | 重度氣喘的臨床回顧 |
| [9363117](https://pubmed.ncbi.nlm.nih.gov/9363117/) | 1996 | 回顧 | Curr Opin Pulm Med | 氣喘急診處置，對 β 促效劑反應不完全者可考慮皮下腎上腺素或 terbutaline |
| [30856157](https://pubmed.ncbi.nlm.nih.gov/30856157/) | 2019 | 評論 | Med Lett Drugs Ther | 非處方 Primatene Mist 重新上市 |

<!-- review:begin hk-lt-20261225-adrenaline-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Adrenaline 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04032119](https://clinicaltrials.gov/study/NCT04032119) | RCT of Gastric ESD With or Without Epineprhine Added Solution | Phase 3 | Completed | 800 | The Chinese University of Hong Kong | 2020-01-10 – 2023-01-31 |
| [NCT07785609](https://clinicaltrials.gov/study/NCT07785609) | A Clinical Trial of MK-2010 With Sacituzumab Tirumotecan (Sac-TMT) in Participants With Solid Tumors (MK-2010) | Phase 2 | Recruiting | 200 | Prince of Wales Hospital ( Site 2301) · Queen Mary Hospital ( Site 2300) | 2026-10-07 – 2031-09-30 |
| [NCT03216395](https://clinicaltrials.gov/study/NCT03216395) | Over-the-scope Clips and Standard Treatments in Endoscopic Control of Acute Bleeding From Non-variceal Upper GI Causes | N/A | Completed | 191 | Endoscopy Centre, Prince of Wales Hospital · Queen Mary Hospital | 2018-01-02 – 2021-01-16 |
| [NCT04773405](https://clinicaltrials.gov/study/NCT04773405) | Minimum Effective Volume for Selective Trunk Block | N/A | Completed | 25 | Department of Anaesthesia & Intensive Care, Prince of Wales Hospital | 2021-03-10 – 2021-11-17 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-adrenaline-1 -->

## 香港上市資訊

本藥在香港共有 16 張許可證，其中單方 6 張、複方 10 張，皆為有效狀態。以下為主要單方許可證：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-00410 | ADRENALINE INJ BP 1:1000 | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-18103 | ADRENALINE INJ 1 IN 10000 | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-50701 | ADRENALINE INJ 1:1000 | 單一成分 | ATLANTIC PHARMACEUTICAL LIMITED | 有效 |
| HK-64269 | JEXT 150 MICROGRAMS SOLUTION FOR INJECTION IN PRE-FILLED PEN 150MCG/0.15ML | 單一成分 | ALK-ABELLO A/S | 有效 |
| HK-64270 | JEXT 300 MICROGRAMS SOLUTION FOR INJECTION IN PRE-FILLED PEN 300MCG/0.3ML | 單一成分 | ALK-ABELLO A/S | 有效 |

上表列出其中 5 張（共 16 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-adrenaline-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Adrenaline 在資料中有 16 項註冊，其中 16 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | adrenaline (as bitartrate) | 6 |
| 有效成分組合（註冊名單原文） | adrenaline (as bitartrate); articaine hydrochloride | 3 |
| 有效成分組合（註冊名單原文） | adrenaline (as bitartrate); lignocaine hydrochloride | 3 |
| 有效成分組合（註冊名單原文） | adrenaline (as hydrochloride); articaine hydrochloride | 2 |
| 有效成分組合（註冊名單原文） | adrenaline (as hydrochloride); lignocaine hydrochloride | 1 |
| 有效成分組合（註冊名單原文） | adrenaline (as bitartrate); bupivacaine hydrochloride | 1 |
| 註冊證持有商 | HENRY SCHEIN HONG KONG LIMITED | 3 |
| 註冊證持有商 | GOWIN DEVELOPMENT LIMITED | 3 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 2 |
| 註冊證持有商 | ALK-ABELLO A/S | 2 |
| 註冊證持有商 | HORSELEY CO LTD | 2 |
| 註冊證持有商 | 其餘 3 項 | 4 |
| 製劑類別 | 複方 | 10 |
| 製劑類別 | 單一成分 | 6 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 16 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-adrenaline-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 已有多個與氣喘、細支氣管炎相關的 Phase 3/4 試驗與 Cochrane 系統性回顧，且機轉（β2 支氣管擴張、α1 減輕水腫）合理。
- 但細支氣管炎的效益有限且不一致，且大型 Phase 3 試驗聚焦於嬰兒細支氣管炎，而非成人 COPD 等阻塞性肺疾病。證據等級的判定以資料中的評分為準，仍需審慎看待。

**若要推進需要：**
- 確認要鎖定的具體族群（氣喘、細支氣管炎或 COPD），並對應各自的療效終點
- 取得 NCT03567473 等大型試驗的最終結果並評估
- 補齊作用機轉資料與原廠仿單中的警語、禁忌與藥物交互作用
- 評估吸入劑型在香港的可及性與劑型適配（目前本地登記以注射劑為主）
- 針對心血管風險與兒童劑量制定安全監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Auvi-Q (epinephrine) prescribing information, kaleo, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6180fb40-7fca-4602-b3da-ce62b8cd2470) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Auvi-Q (epinephrine) prescribing information, kaleo, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6180fb40-7fca-4602-b3da-ce62b8cd2470) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 16 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

