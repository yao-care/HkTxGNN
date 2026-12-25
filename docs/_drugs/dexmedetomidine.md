---
layout: default
title: Dexmedetomidine
parent: 僅模型預測 (L5)
nav_order: 268
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "DEXMEDETOMIDINE"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder", "migraine with brainstem aura", "headache disorder", "trigeminal autonomic cephalalgia"]
description: "Dexmedetomidine：預測新適應症為Nephrogenic syndrome of inappropriate antidiuresis（證據等級 L5）。香港藥劑製品註冊：11 張（有效 10 張）"
---

# Dexmedetomidine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Dexmedetomidine: Nephrogenic syndrome of inappropriate antidiuresis
{: .text-alpha }

## 一句話總結

Dexmedetomidine 是 α2 腎上腺素受體促效劑，在香港以注射濃縮液上市，用於鎮靜。
TxGNN 模型的預測中，證據最完整的是**頭痛疾患 (Headache Disorder)**，目前有 **4 個臨床試驗**和 **7 篇文獻**，但證據主要集中在硬脊膜穿刺後頭痛（PDPH）這個次類型。

> 說明：本報告以預測清單中證據最充分的第 4 名（頭痛疾患）為主要評估對象。第 1 名（腎因性抗利尿不適當症候群，預測分數 0.9960）沒有任何臨床試驗或文獻，且機轉上不合理，故不作為主軸。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN 預測分數 | 0.9960 |
| 證據等級 | L5（僅限 PDPH）；整體頭痛疾患證據有限 |
| 香港上市 | 上市中（有效許可證 10 張／共 11 張） |
| 許可證數 | 11 張（有效 10 張） |
| 建議決策 | Proceed with Guardrails（建議以 PDPH 為範圍進行研究） |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Dexmedetomidine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「PRECEDEX為一種相對選擇性的中樞作用型α 2 -腎上腺素促效劑，具有鎮靜特性。在動物中，於緩慢靜脈輸注低劑量及中劑量（10-300 mcg/kg）後可觀察到α 2 選擇性。」英文原文："PRECEDEX is a relatively selective centrally acting alpha 2 -adrenergic agonist with sedative properties. Alpha 2 selectivity is observed in animals following slow intravenous infusion of low and medium doses (10-300 mcg/kg)."（[DailyMed: Precedex (dexmedetomidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92b7ddaa-e45a-4b64-a802-bb5df8771dd6)，版本日期 2026-06-17；查閱日期 2026-11-19）。根據已知資訊，dexmedetomidine 是高選擇性的中樞 α2 腎上腺素受體促效劑。臨床試驗摘要指出，它具有鎮痛與抗焦慮作用，並可能因腦血管收縮而降低腦血流量。

PDPH 的特徵是腦脊髓液外漏後的嚴重姿勢性頭痛，與腦血管擴張有關。α2 促效作用可能降低疼痛訊號傳遞並減少腦血管擴張，這是其可能有效的機轉依據。霧化（nebulized）給藥是這些研究採用的新途徑。

需注意：這些證據只針對 PDPH（繼發性頭痛），不能推論到原發性頭痛疾患。多數研究樣本小，設計也不一致。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT04910477](https://clinicaltrials.gov/study/NCT04910477) | Phase 3 | 完成 | 90 | 剖腹產後 PDPH：霧化 dexmedetomidine 對比 neostigmine/atropine 與生理食鹽水 |
| [NCT04327726](https://clinicaltrials.gov/study/NCT04327726) | 不適用 (NA) | 完成 | 43 | 脊髓麻醉剖腹產產婦 PDPH：霧化 dexmedetomidine 的療效（隨機對照） |
| [NCT06470854](https://clinicaltrials.gov/study/NCT06470854) | 不適用 (NA) | 完成 | 50 | PDPH：霧化 dexmedetomidine 對比雙側枕大神經阻斷（病例對照） |
| [NCT03513757](https://clinicaltrials.gov/study/NCT03513757) | Phase 4 | 完成 | 40 | 兒童 MRI 鎮靜：propofol 輸注對比 dexmedetomidine 加 propofol；頭痛非主要目標，相關性低 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [41120897](https://pubmed.ncbi.nlm.nih.gov/41120897/) | 2025 | 系統性回顧/統合分析 | BMC Anesthesiology | 評估霧化 dexmedetomidine 治療剖腹產後 PDPH 的療效與安全性 |
| [36651373](https://pubmed.ncbi.nlm.nih.gov/36651373/) | 2023 | RCT | Minerva Anestesiologica | 比較霧化 dexmedetomidine 與 neostigmine/atropine 治療 PDPH |
| [33993346](https://pubmed.ncbi.nlm.nih.gov/33993346/) | 2021 | RCT | Journal of Anesthesia | 在 PDPH 保守治療中加入 dexmedetomidine，並以經顱都卜勒評估腦血流動力學效應 |
| [39799300](https://pubmed.ncbi.nlm.nih.gov/39799300/) | 2025 | 病例報告 | BMC Anesthesiology | 兩例產科 PDPH 使用霧化 dexmedetomidine 治療 |
| [31345663](https://pubmed.ncbi.nlm.nih.gov/31345663/) | 2019 | 評論 | Int J Obstet Anesth | 討論霧化 dexmedetomidine 是否為 PDPH 的解方 |

另有 2 篇文獻（PMID 23757186 的 ADHD 藥物過量回顧、PMID 41700262 的後部可逆性腦病變症候群病例）與本適應症相關性低，未列入。

<!-- review:begin hk-lt-20261225-dexmedetomidine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Dexmedetomidine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02459509](https://clinicaltrials.gov/study/NCT02459509) | A Comparison of Two Doses of Intranasal Dexmedetomidine for Premedication in Children | Phase 4 | Unknown | 140 | Queen Mary Hospital | 2015-06 – 2016-05 |
| [NCT01065701](https://clinicaltrials.gov/study/NCT01065701) | Comparison of Two Doses of Intranasal Dexmedetomidine as Premedication in Children | Phase 3 | Completed | 104 | QUeen Mary Hospital | 2009-07 – 2010-08 |
| [NCT06235606](https://clinicaltrials.gov/study/NCT06235606) | Liposomal Bupivacaine With Standard Bupivacaine Versus Dexmedetomidine With Standard Bupivacaine | Phase 3 | Completed | 96 | The University of Hong Kong | 2024-05-08 – 2026-02-05 |
| [NCT03323593](https://clinicaltrials.gov/study/NCT03323593) | Pharmacokinetics of Different Mode Administration of Intranasal Dexmedetomidine | Phase 3 | Completed | 8 | Queen Mary Hospital | 2013-05 – 2013-12 |
| [NCT01132794](https://clinicaltrials.gov/study/NCT01132794) | A Study to Assess the Analgesia and Sedation Using Intranasal Dexmedetomidine in Third Molar Surgery Under Local Anaesthesia | Phase 3 | Completed | – | Department of Anaesthesiology, The University of Hong Kong | – |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 5 項，表中列出 5 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-dexmedetomidine-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-49806 | PRECEDEX INJ 100MCG/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-66810 | DEXMEDETOMIDINE SANDOZ CONCENTRATE FOR SOLUTION FOR INFUSION 200MCG/2ML | 單一成分 | SANDOZ HONG KONG LIMITED | 已註銷 |
| HK-67869 | DEXMEDETOMIDINE FRESENIUS CONCENTRATE FOR SOLUTION FOR INFUSION 0.2MG/2ML | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-68011 | DEXMEDETOMIDINE B. BRAUN CONCENTRATE FOR SOLUTION FOR INFUSION 200MCG/2ML | 單一成分 | B. BRAUN MEDICAL (HK) LTD | 有效 |
| HK-66522 | DEXMEDETOMIDINE ORION CONCENTRATE FOR SOLUTION FOR INFUSION 200MCG/2ML | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |

上表列出其中 5 張（共 11 張）。

<!-- licenses:end -->

此為 10 張許可證中的 5 張，其餘許可證同為 dexmedetomidine 單方注射製劑。

<!-- review:begin hk-lf-20261225-dexmedetomidine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Dexmedetomidine 在資料中有 11 項註冊，其中 10 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | dexmedetomidine (as hydrochloride) | 10 |
| 註冊證持有商 | B. BRAUN MEDICAL (HK) LTD | 3 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 2 |
| 註冊證持有商 | JINDUN PHARMA (H.K.) LIMITED | 1 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 1 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 1 |
| 註冊證持有商 | 其餘 2 項 | 2 |
| 製劑類別 | 單一成分 | 10 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 10 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-dexmedetomidine-1 -->

## 安全性考量

- **知識圖譜標示的相關疾病（非仿單內容）**：高血壓、低血壓、腎臟疾病、肝臟疾病、膽囊疾病、糖尿病、糖尿病酮酸中毒、房室傳導阻滯、輸尿管積膿。使用前須謹慎評估。
- **藥物交互作用**：共查到 59 筆。中度交互作用包括 morphine、opium、dronabinol、nabilone、diphenoxylate、ethanol、papaverine、sibutramine、amyl nitrite、diazoxide、phentolamine，主要需留意中樞抑制與血壓變化的疊加。
- **血行動力學風險**：dexmedetomidine 可能造成心搏過緩與低血壓，這在頭痛病患，尤其是腦幹型偏頭痛先兆患者中值得留意。

正式的警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**（限於 PDPH 範圍；其他預測適應症為 Hold）

**理由：**
- 頭痛疾患中的 PDPH 有 1 個已完成的 Phase 3 試驗、數項 RCT 與 1 篇 2025 年統合分析，臨床訊號一致。但樣本小、不同研究設計混雜，且僅限繼發性頭痛，不宜外推到整體頭痛疾患。
- 其他預測中，偏頭痛 (migraine disorder) 僅有 1 個招募中的試驗（NCT07769255，n=146，尚無結果），屬 L4 研究問題；腎因性 SIAD、腦幹先兆偏頭痛與三叉自主神經性頭痛皆無證據（L5），其中 SIAD 的機轉上不合理（AVPR2 功能獲得性突變作用於受體，α2 促效無法改善），很可能是計算上的假象。

**若要推進需要：**
- 取得完整仿單，確認核准適應症、警語與禁忌症
- 取得詳細作用機轉資料
- 進行較大規模、設計嚴謹的多中心 RCT，確認霧化 dexmedetomidine 對 PDPH 的療效與劑量
- 確認霧化給藥途徑在香港的法規適用性與製劑可得性
- 建立心率、血壓的監測計畫，特別針對低血壓與房室傳導阻滯高風險族群
- 持續追蹤 NCT07769255 的偏頭痛試驗結果

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Precedex (dexmedetomidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92b7ddaa-e45a-4b64-a802-bb5df8771dd6) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 10 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 5 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

