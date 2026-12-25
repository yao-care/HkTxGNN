---
layout: default
title: Salmeterol
parent: 僅模型預測 (L5)
nav_order: 800
evidence_level: L5
indication_count: 3
monitor_inn: "SALMETEROL"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "atopic eczema"]
last_modified_at: 2026-11-24
description: "Salmeterol：預測新適應症為呼吸道畸形 (respiratory malformation)（證據等級 L5）。香港藥劑製品註冊：15 張（有效 15 張）"
---

# Salmeterol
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

## Salmeterol: 呼吸道畸形 (respiratory malformation)
{: .text-alpha }

## 一句話總結

Salmeterol 是一種長效 β2 腎上腺素受體促效劑（吸入型支氣管擴張劑）。
TxGNN 模型預測它可能對**呼吸道畸形 (respiratory malformation)** 有效，
但目前僅有 **2 個間接相關的臨床試驗**，且沒有直接研究此疾病的文獻，證據相當薄弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 呼吸道畸形 (respiratory malformation) |
| TxGNN 預測分數 | 0.9991 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 15 張／共 15 張） |
| 許可證數 | 15 張（有效 15 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Salmeterol 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Salmeterol是一種選擇性LABA。體外研究顯示，salmeterol對beta 2 -腎上腺素受體的選擇性至少比albuterol高50倍。雖然beta 2 -腎上腺素受體是支氣管平滑肌中主要的腎上腺素受體，而beta 1 -腎上腺素受體是心臟中主要的受體，但人類心臟中亦存在beta 2 -腎上腺素受體，佔beta-腎上腺素受體總數的10%至50%。」英文原文："Salmeterol is a selective LABA. In vitro studies show salmeterol to be at least 50 times more selective for beta 2 -adrenoceptors than albuterol. Although beta 2 -adrenoceptors are the predominant adrenergic receptors in bronchial smooth muscle and beta 1 -adrenoceptors are the predominant receptors in the heart, there are also beta 2 -adrenoceptors in the human heart comprising 10% to 50% of the total beta-adrenoceptors."（[DailyMed: Serevent Diskus (salmeterol xinafoate) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12d9728e-6b5c-4aee-bfb0-745e542ed2e4)，版本日期 2022-10-10；查閱日期 2026-11-19）。就藥理類別而言，salmeterol 屬於長效 β2 受體促效劑，可放鬆氣道平滑肌，並可能影響纖毛擺動頻率與氣道清除功能。

這與呼吸道畸形的關聯並不明確。β2 促效劑對纖毛及氣道清除的調節，理論上可能對部分氣道結構或纖毛異常的疾病有幫助，但對畸形本身並無任何實證。TxGNN 的高分較可能反映模型在網路上與氣道疾病的鄰近性，而非具體的作用機轉。

因此，此預測目前應視為待驗證的假說，而非有依據的治療方向。

## 臨床試驗證據

這兩個試驗均未直接研究呼吸道畸形：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00005110](https://clinicaltrials.gov/study/NCT00005110) | 不適用 | 暫停 | 無資料 | 比較 salmeterol 與 albuterol 或安慰劑長期用於囊狀纖維化，吸入 6 個月；屬間接相關 |
| [NCT01681979](https://clinicaltrials.gov/study/NCT01681979) | 不適用 | 完成 | 1 | 孕期氣喘治療與不良妊娠結局；僅 1 人，無療效資料，關注胎兒安全性 |

## 文獻證據

資料中的文獻多為其他呼吸道疾病、一般性回顧或個案報告，並無直接針對呼吸道畸形的研究。與主題最接近的項目如下：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [34902004](https://pubmed.ncbi.nlm.nih.gov/34902004/) | 2022 | RCT（資料標示為回顧） | JAMA Pediatrics | 吸入型皮質類固醇單用或合併長效 β2 促效劑，用於早產兒童肺功能下降；非針對畸形 |
| [20703071](https://pubmed.ncbi.nlm.nih.gov/20703071/) | 2010 | 個案報告 | Arerugi | 原發性纖毛運動不良症病例，曾被當作氣喘治療；非針對畸形 |

<!-- review:begin hk-lt-20261225-salmeterol-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Salmeterol 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00268216](https://clinicaltrials.gov/study/NCT00268216) | Survival Of Subjects With Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 6228 | GSK Investigational Site | 2000-09 – 2005-11 |
| [NCT01636076](https://clinicaltrials.gov/study/NCT01636076) | Efficacy and Safety of QMF149 vs. Salmeterol Xinafoate/Fluticasone Propionate in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 2 | Completed | 629 | Novartis Investigative Site | 2012-11 – 2013-09 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-salmeterol-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-35936 | SEREVENT INHALER 25MCG/ACTUATION | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-51376 | SEROFLO 125 INHALER | 複方 | CONTROLLED MEDICATIONS LIMITED | 有效 |
| HK-51378 | SEROFLO 50 INHALER | 複方 | CONTROLLED MEDICATIONS LIMITED | 有效 |
| HK-48128 | SERETIDE INHALER 25/50 | 複方 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-44735 | SERETIDE ACCUHALER 50MCG/250MCG | 複方 | GLAXOSMITHKLINE LIMITED | 有效 |

上表列出其中 5 張（共 15 張）。

<!-- licenses:end -->

<!-- review:begin hk-lic-20261201s-salmeterol-1 -->

> **查核更正（2026-12-01）**：原文為「目前香港共有 15 張有效許可證，皆為上市中；」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-salmeterol-1 -->

以上僅列出前 5 張。

<!-- review:begin hk-lf-20261225-salmeterol-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Salmeterol 在資料中有 15 項註冊，其中 15 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | fluticasone propionate; salmeterol (as xinafoate) | 14 |
| 有效成分組合（註冊名單原文） | salmeterol (as xinafoate) | 1 |
| 註冊證持有商 | GLAXOSMITHKLINE LIMITED | 7 |
| 註冊證持有商 | CONTROLLED MEDICATIONS LIMITED | 3 |
| 註冊證持有商 | SIMCERE PHARMACEUTICAL GROUP LIMITED | 3 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 2 |
| 製劑類別 | 複方 | 14 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 15 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-salmeterol-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆潛在交互作用，主要包括：
  - 重大：Clarithromycin
  - 中度：Acarbose、Isometheptene、Famotidine、Epinephrine、Canagliflozin、Dapagliflozin、Empagliflozin 等
  - 輕微：Hydrocortisone、Triamcinolone、Dexamethasone、Budesonide 等

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前僅有模型預測分數，兩個相關試驗均與呼吸道畸形無直接關係，且沒有直接研究此疾病的文獻，證據等級為 L5。
- 作用機轉的連結薄弱，不足以支持進一步投入。

**若要推進需要：**
- 從呼吸道畸形的疾病生物學出發，建立具體的機轉假說
- 取得 salmeterol 完整的作用機轉資料
- 取得香港仿單的警語與禁忌症資料
- 先進行臨床前或小型探索性研究，確認是否有任何療效訊號

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Serevent Diskus (salmeterol xinafoate) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12d9728e-6b5c-4aee-bfb0-745e542ed2e4) |
| 2026-12-01 | 「15 張有效，皆上市中」→ 刪除（保留「以上僅列出前 5 張」） | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 15 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

