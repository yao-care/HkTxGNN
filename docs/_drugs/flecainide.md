---
layout: default
title: Flecainide
parent: 中證據等級 (L3-L4)
nav_order: 379
drugbank_id: DB01195
evidence_level: L3
indication_count: 9
last_modified_at: 2026-11-24
description: "Flecainide：預測新適應症為中風 (stroke disorder)（證據等級 L3）。原適應症：心房顫動 (atrial fibrillation)"
monitor_inn: "Flecainide"
predicted_indications: ["stroke disorder", "sick sinus syndrome 2, autosomal dominant", "ABri amyloidosis", "sarcoglycanopathy", "Wildervanck syndrome", "macrocephaly, dysmorphic facies, and psychomotor retardation", "duodenal obstruction", "cerebrovascular disorder", "nephrogenic syndrome of inappropriate antidiuresis"]
---

# Flecainide
{: .fs-9 }

證據等級: **L3** | 預測適應症: **9** 個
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

## Flecainide：從心房顫動到中風
{: .text-alpha }

## 一句話總結

Flecainide 是 IC 類鈉離子通道阻斷劑，原本用於心房顫動 (atrial fibrillation) 的節律控制。
TxGNN 模型預測它可能對**中風 (stroke disorder)** 有效，但目前只有 **1 個間接相關的 Phase 3 臨床試驗**和一批以心房顫動管理為主的文獻，證據屬於間接推論。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 心房顫動 (atrial fibrillation) |
| 預測新適應症 | 中風 (stroke disorder) |
| TxGNN 預測分數 | 0.9991 |
| 證據等級 | L3 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Flecainide 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Flecainide具有局部麻醉活性，屬於膜穩定性（第1類）抗心律不整藥物；其電生理作用具有IC類抗心律不整藥物的特徵。電生理學 在人體中，flecainide會使心臟各部位的心內傳導呈劑量相關性減緩，其中對希氏-浦金埃氏系統（H-V傳導）的影響最大。」英文原文："Flecainide has local anesthetic activity and belongs to the membrane stabilizing (Class 1) group of antiarrhythmic agents; it has electrophysiologic effects characteristic of the IC class of antiarrhythmics. Electrophysiology In man, flecainide produces a dose-related decrease in intracardiac conduction in all parts of the heart with the greatest effect on the His-Purkinje system (H-V conduction)."（[DailyMed: flecainide acetate prescribing information, Amneal Pharmaceuticals of New York LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee9595d5-08a1-4529-9215-ddc3c7f929c4)，版本日期 2026-06-11；查閱日期 2026-11-19）。已知 Flecainide 是 IC 類鈉離子通道阻斷劑，用於心房顫動的節律控制。

心房顫動是心源性栓塞中風的主要危險因子。若 Flecainide 能維持竇性心律，理論上可能間接降低中風風險。這種關聯是經由抑制心房顫動所間接產生的，並非直接的神經保護作用。

需要注意，目前沒有直接證據顯示 Flecainide 能預防中風。相關臨床試驗的主要終點是心律不整，而不是中風復發。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT05213104](https://clinicaltrials.gov/study/NCT05213104) | Phase 3 | 進行中（已停止招募） | 186 | 評估 Flecainide 能否降低卵圓孔未閉 (PFO) 關閉術後的心房心律不整風險。族群與隱源性中風相關，但終點為心律不整，對中風只有間接支持 |

<!-- review:begin hk-lang-20270101-flecainide-1 -->

> **查核更正（2027-01-01）**：原文為「[NCT05213104](https://clinicaltrials.gov/study/NCT05213104)／Phase 3／進行中（已停止招募）／186／評估 Flecainide 能否降低卵圓孔未閉 (PFO) 關閉術後的心房心律不整風險。族群與隱源性中風相關，但終點為心律不整，對中風только間接支持」。更正：正文混入了本站語言以外的字（產生報告時帶進來的）。只改寫法，事實、模型預測、證據等級與決策都不動。依據：[本站語言設定 HkTxGNN/docs/_config.yml 的 lang（頁面正文一律用這個語言）](https://github.com/yao-care/HkTxGNN/blob/main/docs/_config.yml)；[正文語言判定程式（母 repo yao-care/txgnn 的 .claude/report_lang.py，2027-01-01 起由各站 gate 執行）](https://github.com/yao-care/txgnn)。

<!-- review:end hk-lang-20270101-flecainide-1 -->

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38702961](https://pubmed.ncbi.nlm.nih.gov/38702961/) | 2024 | Cohort | Europace | EAST-AFNET 4 試驗中，探討 Flecainide 與 propafenone 長期用於早期節律控制的安全性與療效 |
| [25430048](https://pubmed.ncbi.nlm.nih.gov/25430048/) | 2014 | Review | BMJ Clinical Evidence | 急性心房顫動回顧，指出其會增加中風與心衰竭風險 |
| [21718559](https://pubmed.ncbi.nlm.nih.gov/21718559/) | 2011 | Review | BMJ Clinical Evidence | 急性心房顫動的處置，說明危險因子與中風風險 |
| [19265095](https://pubmed.ncbi.nlm.nih.gov/19265095/) | 2009 | Review | Chest | 急性心房顫動處置，涵蓋心率控制與節律控制策略及血栓栓塞風險 |
| [38551548](https://pubmed.ncbi.nlm.nih.gov/38551548/) | 2024 | Review | JACC Clin Electrophysiol | 1C 類抗心律不整藥用於抑制早發性心室收縮，指引目前限制其用於結構性心臟病 |
| [37109225](https://pubmed.ncbi.nlm.nih.gov/37109225/) | 2023 | 隨機開放試驗（前導） | J Clin Med | 比較 carvedilol 與 flecainide 治療特發性流出道早發性心室收縮 |
| [41954064](https://pubmed.ncbi.nlm.nih.gov/41954064/) | 2026 | 研究 | J Am Heart Assoc | 1C 類抗心律不整藥用於心房顫動的長期結果 |
| [35114252](https://pubmed.ncbi.nlm.nih.gov/35114252/) | 2022 | 基礎研究 | J Mol Cell Cardiol | 心房鈉通道的生物物理特性使 Flecainide 在心房中更有效 |

以上文獻多為心房顫動管理的回顧或觀察性研究，沒有直接證明 Flecainide 能預防中風。

---

<!-- review:begin hk-lt-20261225-flecainide-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Flecainide 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT06096337](https://clinicaltrials.gov/study/NCT06096337) | Pulsed Field Ablation (PFA) vs Anti-Arrhythmic Drug (AAD) Therapy as a First Line Treatment for Persistent Atrial Fibrillation | N/A | Active Not Recruiting | 484 | Queen Mary Hospital · Prince of Wales Hospital | 2023-12-28 – 2028-02-04 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-flecainide-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-24395 | TAMBOCOR TAB 100MG | 單一成分 | INOVA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |
| HK-56748 | VICK-FLECAINIDE TAB 100MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-60854 | TAMBOCOR CR CAP 200MG | 單一成分 | INOVA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |
| HK-60853 | TAMBOCOR CR CAP 100MG | 單一成分 | INOVA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |
| HK-56061 | APO-FLECAINIDE TAB 100MG | 單一成分 | HIND WING CO LTD | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-flecainide-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Flecainide 在資料中有 6 項註冊，其中 6 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | flecainide acetate | 6 |
| 註冊證持有商 | INOVA PHARMACEUTICALS (HONG KONG) LIMITED | 3 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | CONTROLLED MEDICATIONS LIMITED | 1 |
| 製劑類別 | 單一成分 | 6 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-flecainide-1 -->

## 安全性考量

- **知識圖譜標示的相關疾病（禁忌或需謹慎）**：腎臟疾病、肝臟疾病、膽囊疾病、心肌梗塞、冠狀動脈血栓、房室傳導阻滯、病竇症候群、缺鉀、血紅素病變等。此資訊來自知識圖譜，並非仿單內容。
- **藥物交互作用**：共查得 100 筆，主要包括：
  - 嚴重 (Major)：Dolasetron、Eliglustat
  - 中度 (Moderate)：Clarithromycin、Levofloxacin、Bupropion、Cimetidine、Famotidine、Palonosetron、Trospium 等
- **文獻提示的風險**：可能引發心律不整（proarrhythmia）；過量時可能誘發 Brugada 波型；結構性心臟病患者使用受限。

其餘警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 中風的預測完全屬於間接推論，唯一的 Phase 3 試驗終點為心律不整，文獻也以心房顫動管理為主，沒有直接證據。
- Flecainide 在結構性心臟病、心肌梗塞及傳導疾病患者有明確的安全疑慮，需要嚴格的防護措施。

**若要推進需要：**
- 以中風或腦血管事件為主要終點的直接臨床證據（例如 NCT05213104 的最終結果，以及相關追蹤分析）
- 詳細的作用機轉資料
- 取得香港原廠仿單的警語與禁忌資料，完成安全性篩選
- 明確界定適用族群（排除結構性心臟病與傳導異常），並評估與抗凝血劑併用的交互作用

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: flecainide acetate prescribing information, Amneal Pharmaceuticals of New York LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee9595d5-08a1-4529-9215-ddc3c7f929c4) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |
| 2027-01-01 | [NCT05213104](https://clinicaltrials.gov/study/NCT05213104)／Phase 3／進行中（已停止招募）／186／評估 Flecainide 能否降低卵圓孔未閉 (PFO) 關閉術後的心房心律不整風險。族群與隱源性中風相關，但終點為心律不整，對中風только間接支持 | 更正 | [本站語言設定 HkTxGNN/docs/_config.yml 的 lang（頁面正文一律用這個語言）](https://github.com/yao-care/HkTxGNN/blob/main/docs/_config.yml)；[正文語言判定程式（母 repo yao-care/txgnn 的 .claude/report_lang.py，2027-01-01 起由各站 gate 執行）](https://github.com/yao-care/txgnn) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

