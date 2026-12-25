---
layout: default
title: Trametinib
parent: 僅模型預測 (L5)
nav_order: 894
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "TRAMETINIB"
predicted_indications: ["choroideremia"]
description: "Trametinib：預測新適應症為Choroideremia（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Trametinib
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Trametinib: Choroideremia
{: .text-alpha }

## 一句話總結

Trametinib 是一種 MEK 抑制劑，原本用於治療轉移性黑色素瘤。
TxGNN 模型預測排名最高的新適應症為脈絡膜缺失症，但該預測缺乏生物學依據。本報告以證據最充分的**非皮膚性黑色素瘤 (Non-cutaneous Melanoma)** 為主要評估對象，目前有 **10 個臨床試驗**，但尚無直接針對該族群的文獻。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Choroideremia |
| TxGNN 預測分數 | 0.9931 |
| 證據等級 | L5（有已完成的 Phase 2 試驗，但規模很小，且多為混合族群） |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Proceed with Guardrails |

> 說明：TxGNN 分數排名第 1 的是脈絡膜缺失症 (Choroideremia, 0.9931)。此疾病為 X 染色體連鎖視網膜退化，由 CHM (REP1) 基因缺失引起，與 MAPK 路徑過度活化無關，也沒有任何試驗或文獻支持，分數很可能是網路傳播造成的假象，建議 Hold。因此本報告改以排名第 2、證據較充分的非皮膚性黑色素瘤為主軸。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Trametinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Trametinib 為有絲分裂原活化細胞外訊號調節激酶 1（MEK1）及 MEK2 活化以及 MEK1 與 MEK2 激酶活性之可逆性抑制劑。MEK 蛋白為細胞外訊號相關激酶（ERK）路徑之上游調節因子，該路徑會促進細胞增生。」英文原文："Trametinib is a reversible inhibitor of mitogen-activated extracellular signal-regulated kinase 1 (MEK1) and MEK2 activation and of MEK1 and MEK2 kinase activity. MEK proteins are upstream regulators of the extracellular signal-related kinase (ERK) pathway, which promotes cellular proliferation."（[DailyMed: Mekinist (trametinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0002ad27-779d-42ab-83b5-bc65453412a1)，版本日期 2026-05-07；查閱日期 2026-11-19）。不過，藥理資料顯示 trametinib 的標的是 MEK1 (MAP2K1) 與 MEK2 (MAP2K2)，位於 BRAF/NRAS 下游的 MAPK 訊號路徑。此路徑在黑色素瘤中經常被活化，這也是 trametinib 用於 BRAF V600 突變黑色素瘤的基礎。

非皮膚性黑色素瘤（黏膜、肢端、葡萄膜等）與原適應症同屬黑色素瘤，但生物學特性差異大。帶有 BRAF V600 突變的腫瘤，理論上可能對 dabrafenib 合併 trametinib 有反應；葡萄膜黑色素瘤主要由 GNAQ/GNA11 驅動，機轉依據較弱。

現有 Phase 2 試驗多收納混合或不限腫瘤類型的族群，無法確認特定亞型的療效，也沒有 Phase 3 RCT。因此這個預測在機轉上合理，但需要亞型專屬的證據驗證。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02296112](https://clinicaltrials.gov/study/NCT02296112) | Phase 2 | 完成 | 9 | Trametinib 用於 BRAF 非 V600 突變黑色素瘤；樣本極小，統計檢定力有限 |
| [NCT04439292](https://clinicaltrials.gov/study/NCT04439292) | Phase 2 | 進行中（不招募） | 44 | NCI-MATCH H 組：dabrafenib + trametinib 用於 BRAF V600 突變腫瘤（不限腫瘤類型），黑色素瘤訊號為間接 |
| [NCT03944356](https://clinicaltrials.gov/study/NCT03944356) | N/A | 完成 | 232 | 輔助性 dabrafenib + trametinib 在黑色素瘤的真實世界使用觀察研究；非皮膚性亞型占比不明 |
| [NCT05907304](https://clinicaltrials.gov/study/NCT05907304) | Phase 1 | 進行中（不招募） | 86 | Naporafenib + trametinib 用於 RAS Q61X 突變實體瘤；機轉相符，尚無結果 |
| [NCT02872259](https://clinicaltrials.gov/study/NCT02872259) | Phase 1/2 | 完成 | 74 | BGB324 合併 pembrolizumab 或 dabrafenib/trametinib；無法區分 trametinib 的貢獻 |
| [NCT02410863](https://clinicaltrials.gov/study/NCT02410863) | Phase 2 | 終止 | 10 | BRAF 突變轉移性黑色素瘤的標靶治療最佳化；樣本小、可用證據有限 |
| [NCT02974725](https://clinicaltrials.gov/study/NCT02974725) | Phase 1 | 終止 | 241 | LXH254 相關組合（含 trametinib）用於 NSCLC 或 NRAS 突變黑色素瘤；早期且已終止 |
| [NCT03340506](https://clinicaltrials.gov/study/NCT03340506) | Phase 4 | 招募中 | 100 | 長期安全性延伸試驗，未提供新的療效證據 |
| [NCT02416232](https://clinicaltrials.gov/study/NCT02416232) | N/A | 已不可用 | — | Trametinib 用於 BRAF V600E/K 突變皮膚黑色素瘤的擴展使用研究；無療效終點 |
| [NCT07440290](https://clinicaltrials.gov/study/NCT07440290) | Phase 2/3 | 招募中 | 30 | DETERMINE 平台試驗：dabrafenib + trametinib 用於 BRAF V600 突變癌症，預計 2026-04 開始 |

另有 NCT05275374（XP-102 合併 trametinib，Phase 1/2，尚未招募）屬前瞻性試驗，目前無資料，未列入上表。

---

## 文獻證據

非皮膚性黑色素瘤目前無相關文獻。

與其他預測新適應症相關的文獻僅有病例報告：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31361915](https://pubmed.ncbi.nlm.nih.gov/31361915/) | 2020 | 病例報告＋文獻回顧 | Clin Exp Dermatol | 兩例 BRAF 突變結膜黑色素瘤（上皮樣細胞型），其中一例使用 vemurafenib 治療轉移；支持眼部黑色素瘤中 BRAF 標靶治療的合理性（對應眼瞼黑色素瘤、上皮樣細胞黑色素瘤） |
| [31747798](https://pubmed.ncbi.nlm.nih.gov/31747798/) | 2019 | 病例報告＋文獻回顧 | J Investig Med High Impact Case Rep | 日本 15 例淚囊黑色素瘤回顧，病理為大型上皮樣細胞 |
| [42583475](https://pubmed.ncbi.nlm.nih.gov/42583475/) | 2026 | 病例報告 | Ann Med Surg | 無已知原發病灶的早期轉移性 BRAF V600E 突變黑色素瘤 |

---

<!-- review:begin hk-lt-20261225-trametinib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Trametinib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03899155](https://clinicaltrials.gov/study/NCT03899155) | Pan Tumor Rollover Study | Phase 2 | Recruiting | 1500 | Queen Mary Hospital | 2019-08-09 – 2029-08-25 |
| [NCT05786924](https://clinicaltrials.gov/study/NCT05786924) | Phase 1/2 Trial of S241656 in Selected RAS/MAPK Mutation- Positive Malignancies | Phase 1/2 | Recruiting | 623 | Queen Mary Hospital · Prince of Wales | 2023-04-18 – 2028-06 |
| [NCT02083354](https://clinicaltrials.gov/study/NCT02083354) | Study to Investigate the Objective Response Rate of Dabrafenib in Combination With Trametinib in Subjects With BRAF V600 Mutation-Positive Melanoma | Phase 2 | Completed | 77 | Novartis Investigative Site | 2014-03-18 – 2021-04-19 |
| [NCT03333343](https://clinicaltrials.gov/study/NCT03333343) | Study of EGF816 in Combination With Selected Targeted Agents in EGFR-mutant NSCLC | Phase 1 | Active Not Recruiting | 105 | Novartis Investigative Site | 2018-01-29 – 2027-07-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-trametinib-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64520 | MEKINIST TABLETS 0.5MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-64521 | MEKINIST TABLETS 2MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單方，持有者為 Novartis Pharmaceuticals (HK) Limited。

<!-- review:begin hk-lic-20261201s-trametinib-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證皆為單方、有效，持有者為 Novartis Pharmaceuticals (HK) Limited。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-trametinib-1 -->

---

<!-- review:begin hk-lf-20261225-trametinib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Trametinib 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | trametinib (as dimethyl sulfoxide) | 2 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-trametinib-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（MEK 抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

---

## 安全性考量

- **藥物交互作用**：已查詢到 15 筆藥物交互作用，等級皆為中度，包括：
  - Dabrafenib、Encorafenib（BRAF 抑制劑）
  - Enzalutamide、Apalutamide
  - Brigatinib、Erdafitinib、Gilteritinib、Idelalisib、Tucatinib、Midostaurin
  - Fostamatinib、Elagolix、Isavuconazonium、Lasmiditan、Sarecycline
- 另有藥理資料指出 trametinib 的作用標的為 MEK1 與 MEK2。

其餘警語與禁忌症資料，請參考原廠仿單。

---

## 結論與下一步

**決策：Proceed with Guardrails**（針對非皮膚性黑色素瘤）

**理由：**
- MEK 抑制劑在 BRAF 突變黑色素瘤中有明確機轉，且已有已完成的 Phase 2 試驗，但規模小（n=9），且多為混合族群，無法確認非皮膚性亞型的療效。
- 其他預測適應症的建議：脈絡膜缺失症與陰囊黑色素瘤為 Hold；上皮樣細胞黑色素瘤與眼瞼黑色素瘤僅有病例報告，列為研究問題 (Research Question)。

**若要推進需要：**
- 依亞型（黏膜、肢端、葡萄膜）及 BRAF/NRAS/GNAQ 突變狀態分層的療效資料
- 以非皮膚性黑色素瘤為主體的 Phase 2/3 試驗，並限定 BRAF V600 突變族群
- 完整的作用機轉資料與香港仿單的警語、禁忌症
- 與 BRAF 抑制劑等併用藥物的交互作用監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Mekinist (trametinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0002ad27-779d-42ab-83b5-bc65453412a1) |
| 2026-12-01 | 「兩張皆單方、有效」→「上表所列皆為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

