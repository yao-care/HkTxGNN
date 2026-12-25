---
layout: default
title: Ketamine
parent: 高證據等級 (L1-L2)
nav_order: 496
evidence_level: L2
indication_count: 1
last_modified_at: 2026-11-24
description: "Ketamine：預測新適應症為頭痛疾患 (Headache Disorder)（證據等級 L2）。原適應症：香港許可證未列載適應症文字"
monitor_inn: "KETAMINE"
predicted_indications: ["headache disorder"]
---

# Ketamine
{: .fs-9 }

證據等級: **L2** | 預測適應症: **1** 個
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

## Ketamine：從麻醉用途到頭痛疾患
{: .text-alpha }

## 一句話總結

Ketamine（氯胺酮）是一種 NMDA 受體拮抗劑，在香港以注射劑形式上市。
TxGNN 模型預測它可能對**頭痛疾患 (Headache Disorder)** 有效，
目前有 **9 個臨床試驗**和 **20 篇文獻**支持這個方向，其中 1 個 Phase 3 隨機試驗已完成。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未列載適應症文字 |
| 預測新適應症 | 頭痛疾患 (Headache Disorder) |
| TxGNN 預測分數 | 0.9933 |
| 證據等級 | L2 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Proceed with Guardrails |

> 說明：已完成的 Phase 3 RCT 只有 1 個（THINK 試驗），未達 L1 的「≥2 個」門檻，故依判定規則評為 L2。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ketamine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「KETALAR是ketamine的外消旋混合物，為N-methyl-D-aspartate（NMDA）受體（一種離子型glutamate受體）的非選擇性、非競爭性拮抗劑。Ketamine的主要循環代謝物（norketamine）在同一受體上顯示活性，但親和力較低。」英文原文："KETALAR, a racemic mixture of ketamine, is a non-selective, non-competitive antagonist of the N-methyl-D-aspartate (NMDA) receptor, an ionotropic glutamate receptor. The major circulating metabolite of ketamine (norketamine) demonstrated activity at the same receptor with less affinity."（[DailyMed: Ketalar (ketamine hydrochloride) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14e8f864-8b8a-4e7e-8439-e510d3107063)，版本日期 2026-03-27；查閱日期 2026-11-19）。Ketamine 是 NMDA 受體拮抗劑。麩胺酸訊號與中樞敏化被認為和偏頭痛、叢集性頭痛及慢性頭痛有關。

阻斷 NMDA 受體，可能抑制皮質擴散性抑制（cortical spreading depression）、三叉神經血管痛覺傳導與中樞敏化，因此在難治型或急性頭痛上有合理的止痛作用。

此外，相關的系統性回顧與回溯性世代研究（見下方文獻）已探討 Ketamine 對偏頭痛及其他原發性頭痛的效果，與模型預測方向一致。原適應症與新適應症的相似度分析目前尚無資料。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT03081416](https://clinicaltrials.gov/study/NCT03081416) | Phase 3 | 完成 | 80 | THINK 試驗：鼻內 Ketamine 對比標準治療用於急診原發性頭痛（結果未提供） |
| [NCT05306899](https://clinicaltrials.gov/study/NCT05306899) | Phase 3 | 招募中 | 56 | KetHead：高劑量靜脈 Ketamine 用於慢性每日頭痛，尚無療效數據 |
| [NCT04814381](https://clinicaltrials.gov/study/NCT04814381) | Phase 4 | 完成 | 93 | 單次 Ketamine 併用硫酸鎂治療難治型慢性叢集性頭痛 |
| [NCT02657031](https://clinicaltrials.gov/study/NCT02657031) | Phase 4 | 完成 | 54 | 急診低劑量 Ketamine 對比 Compazine 控制頭痛 |
| [NCT03221569](https://clinicaltrials.gov/study/NCT03221569) | Phase 4 | 狀態未知 | 60 | Ketamine 對比 Ketorolac 治療緊張型頭痛 |
| [NCT02697071](https://clinicaltrials.gov/study/NCT02697071) | N/A | 完成 | 34 | 安慰劑對照：次麻醉劑量 Ketamine 治療急診急性偏頭痛型頭痛 |
| [NCT04179266](https://clinicaltrials.gov/study/NCT04179266) | Phase 1/2 | 完成 | 23 | 鼻內 Ketamine 噴劑治療慢性叢集性頭痛的概念驗證 |
| [NCT04860713](https://clinicaltrials.gov/study/NCT04860713) | Phase 4 | 完成 | 5 | 口服 Ketamine + 阿斯匹靈對比 Rimegepant；樣本過小，難下結論 |
| [NCT02403687](https://clinicaltrials.gov/study/NCT02403687) | N/A | 完成 | 300 | PACE 研究：一般鎮痛複方觀察研究，與 Ketamine 頭痛的關聯不明確 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [41321235](https://pubmed.ncbi.nlm.nih.gov/41321235/) | 2026 | 指引 | Headache | 美國頭痛學會更新急診偏頭痛急性治療的注射藥物證據評估 |
| [34703891](https://pubmed.ncbi.nlm.nih.gov/34703891/) | 2021 | 系統性回顧 | J Dent Anesth Pain Med | 評估 Ketamine 對偏頭痛及其他原發性頭痛，相較安慰劑與其他藥物的療效 |
| [36310189](https://pubmed.ncbi.nlm.nih.gov/36310189/) | 2023 | 系統性回顧與統合分析 | J Neurol | 難治型慢性叢集性頭痛的預防性治療 |
| [35356451](https://pubmed.ncbi.nlm.nih.gov/35356451/) | 2022 | 回溯性世代研究 | Front Neurol | 靜脈 Lidocaine 與 Ketamine 輸注用於頭痛疾患的療效、持續時間與安全性 |
| [34919214](https://pubmed.ncbi.nlm.nih.gov/34919214/) | 2022 | Review | Drugs | 叢集性頭痛的藥物治療回顧 |
| [32189074](https://pubmed.ncbi.nlm.nih.gov/32189074/) | 2020 | Review | Curr Neurol Neurosci Rep | 成人頭痛的急診與住院處置 |
| [32410204](https://pubmed.ncbi.nlm.nih.gov/32410204/) | 2020 | Review | Curr Neurol Neurosci Rep | 兒童與青少年頭痛的急診與住院處置 |
| [38870050](https://pubmed.ncbi.nlm.nih.gov/38870050/) | 2024 | Review | Expert Rev Neurother | 三叉神經痛藥物更新，Ketamine 可能作為輔助或單一治療選項 |
| [35416105](https://pubmed.ncbi.nlm.nih.gov/35416105/) | 2022 | Review | Expert Opin Drug Saf | Ketamine 與 Esketamine 治療憂鬱症的長期安全性 |
| [38914860](https://pubmed.ncbi.nlm.nih.gov/38914860/) | 2024 | RCT | Nat Med | 緩釋 Ketamine 錠劑治療難治型憂鬱症的 Phase 2 試驗（非頭痛，屬間接資料） |

<!-- review:begin hk-lt-20261225-ketamine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ketamine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02729805](https://clinicaltrials.gov/study/NCT02729805) | Intraoperative Ketamine on Chronic Pain After Mastectomy | Phase 4 | Suspended | 135 | The University of Hong Kong | 2015-08-18 – 2024-06 |
| [NCT02021240](https://clinicaltrials.gov/study/NCT02021240) | Ketamine in Post-operative Dental Pain and Recovery | Phase 3 | Completed | 150 | Oral and Maxillofacial Surgery, Faculty of Dentistry, The University of Hong Kong | 2014-02-10 – 2016-04-18 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ketamine-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-37715 | KETAMINE INJ 10% (VET) | 單一成分 | ALFAMEDIC LIMITED | 有效 |
| HK-07901 | KETALAR INJ 10MG/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-61875 | KETAMINE-HAMELN SOLUTION FOR INJECTION 50MG/ML | 單一成分 | MEKIM LTD | 有效 |
| HK-07197 | KETALAR INJ 50MG/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

> 註：HK-37715 的品名標示為獸醫用（VET）。

<!-- review:begin hk-lf-20261225-ketamine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ketamine 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ketamine (as hydrochloride) | 4 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 2 |
| 註冊證持有商 | ALFAMEDIC LIMITED | 1 |
| 註冊證持有商 | MEKIM LTD | 1 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ketamine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自藥物－疾病關聯資料，非仿單文字）：高血壓、腦中風與腦血管疾患、心肌梗塞、冠狀動脈疾病與心肌缺血、物質濫用／依賴、呼吸衰竭、甲狀腺功能亢進（含 Graves 病）、譫妄、顱內高壓（含假性腦瘤）、高眼壓、血紅素病變。
- **藥物交互作用**：共查得 100 筆，以下為部分中度交互作用：Morphine、Diphenoxylate、Dronabinol、Metoclopramide、Nabilone、Opium（可能增加中樞抑制）；Sibutramine、Phentermine、Ephedrine、Fenfluramine、Isometheptene、外用 Epinephrine（可能加重心血管刺激）。
- 其他警語與正式禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 已有 1 個完成的 Phase 3 RCT（THINK）及多個 Phase 4／隨機試驗直接測試 Ketamine 於頭痛，另有一項 Phase 3 試驗進行中，方向一致且機轉合理。
- 但已完成試驗的結果數據未提供，樣本普遍偏小，且心血管、顱內壓、濫用風險明確，需設置安全防護。

**若要推進需要：**
- 取得 THINK（NCT03081416）及其他已完成試驗的實際療效與安全性結果。
- 追蹤 KetHead（NCT05306899）的結果。
- 補齊香港仿單的警語、禁忌症與核准適應症。
- 補充 DrugBank 的作用機轉資料。
- 確認給藥途徑（靜脈、鼻內等）與香港現有注射劑型的相容性。
- 制定篩選高血壓、心腦血管疾病、顱內高壓及物質濫用病史的排除標準，並規劃血壓與精神症狀監測。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ketalar (ketamine hydrochloride) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14e8f864-8b8a-4e7e-8439-e510d3107063) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

