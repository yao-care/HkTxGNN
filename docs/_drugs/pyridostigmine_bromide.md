---
layout: default
title: Pyridostigmine Bromide
parent: 僅模型預測 (L5)
nav_order: 891
evidence_level: L5
indication_count: 4
drugbank_id: DB00545
monitor_inn: "Pyridostigmine"
predicted_indications: ["autoimmune disease of peripheral nervous system", "disease of receptor activity", "hypersplenism (disease)", "atypical hemolytic-uremic syndrome with B factor anomaly"]
last_modified_at: 2026-12-22
description: "Pyridostigmine Bromide：預測新適應症為週邊神經系統自體免疫疾病 (autoimmune disease of peripheral nervous system)（證據等級 L5）。香港藥劑製品註冊：6 張（有效 6 張）"
---

# Pyridostigmine Bromide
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

## Pyridostigmine Bromide: 週邊神經系統自體免疫疾病 (autoimmune disease of peripheral nervous system)
{: .text-alpha }

## 一句話總結

Pyridostigmine Bromide 是一種可逆性乙醯膽鹼酯酶抑制劑，在香港已有多張單一成分許可證。
TxGNN 模型預測它可能對**週邊神經系統自體免疫疾病 (autoimmune disease of peripheral nervous system)** 有效，
目前**無臨床試驗登記**，但有 **20 篇文獻**（以重症肌無力相關的回顧與個案報告為主）支持這個方向，且文獻多未直接針對此預測疾病本身。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 週邊神經系統自體免疫疾病 (autoimmune disease of peripheral nervous system) |
| TxGNN 預測分數 | 0.9975 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Pyridostigmine Bromide 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Pyridostigmine bromide口服溶液可抑制膽鹼酯酶對乙醯膽鹼的破壞，從而使神經衝動更順暢地通過神經肌肉接合處傳遞。Pyridostigmine是neostigmine（Prostigmine TM ）的類似物，但在某些具臨床意義的方面與其不同；例如，pyridostigmine的特點為作用持續時間較長，且胃腸道副作用較少。」英文原文："Pyridostigmine bromide oral solution inhibits the destruction of acetylcholine by cholinesterase and thereby permits freer transmission of nerve impulses across the neuromuscular junction. Pyridostigmine is an analog of neostigmine (Prostigmine TM ), but differs from it in certain clinically significant respects; for example, pyridostigmine is characterized by a longer duration of action and fewer gastrointestinal side effects."（[DailyMed: Pryidostigmine Bromide (pyridostigmine bromide) prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=beda905e-005a-439d-ac74-92db4e269780)，版本日期 2022-09-07；查閱日期 2026-12-22）。根據已知藥理，Pyridostigmine 是可逆性乙醯膽鹼酯酶抑制劑，能抑制乙醯膽鹼分解，提高突觸間隙的乙醯膽鹼濃度。

在神經肌肉接合處受損的自體免疫疾病（如重症肌無力，包含抗 AChR 與抗 MuSK 型）中，突觸後受體功能下降，提高乙醯膽鹼可症狀性改善神經肌肉傳導。文獻也提到它與藍伯-伊頓肌無力症候群、自體免疫性自主神經節病變等疾病相關，後者可能受惠於增強膽鹼性神經節傳導。需強調此效果是症狀緩解，並非改變疾病進程。

需注意的限制：收錄的文獻多為回顧、個案報告與機轉研究，沒有針對「週邊神經系統自體免疫疾病」這一預測疾病本身的臨床試驗或對照研究。依證據等級規則，沒有直接研究該疾病本身的證據，只能判為 L5。另有文獻指出，抗 MuSK 型重症肌無力使用 Pyridostigmine 可能效果不佳甚至有害，需謹慎。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38494283](https://pubmed.ncbi.nlm.nih.gov/38494283/) | 2024 | Review | Handbook of Clinical Neurology | 重症肌無力的病理機轉、診斷與治療總覽 |
| [27704496](https://pubmed.ncbi.nlm.nih.gov/27704496/) | 2016 | Review | Seminars in Neurology | 重症肌無力因 AChR 或 MuSK 等抗體導致接合處受體減少 |
| [29381222](https://pubmed.ncbi.nlm.nih.gov/29381222/) | 2018 | Review | Annals of the New York Academy of Sciences | 先天性肌無力症候群治療策略，乙醯膽鹼酯酶抑制劑（主要為 Pyridostigmine）為主要藥物之一 |
| [25159928](https://pubmed.ncbi.nlm.nih.gov/25159928/) | 2014 | Review | Current Opinion in Neurology | 抗 MuSK 型重症肌無力的臨床與基礎科學 |
| [34291446](https://pubmed.ncbi.nlm.nih.gov/34291446/) | 2021 | Review | Revista de Neurologia | 藍伯-伊頓肌無力症候群早期診斷後可儘早開始症狀治療 |
| [39590927](https://pubmed.ncbi.nlm.nih.gov/39590927/) | 2024 | Review | Journal of Clinical Neuromuscular Disease | 神經肌肉接合處文獻更新，提到大型試驗顯示 Pyridostigmine 對 MuSK 型重症肌無力有不良影響 |
| [18351521](https://pubmed.ncbi.nlm.nih.gov/18351521/) | 2008 | Review | Seminars in Neurology | 自主神經系統疾病的評估與處置 |
| [22768972](https://pubmed.ncbi.nlm.nih.gov/22768972/) | 2012 | Review | Expert Opinion on Therapeutic Patents | 乙醯膽鹼酯酶抑制劑專利回顧 |
| [20837310](https://pubmed.ncbi.nlm.nih.gov/20837310/) | 2010 | Cohort | Pediatric Neurology | 自體免疫自主神經節病變個案，合併免疫球蛋白與症狀治療後逐漸改善 |
| [33421278](https://pubmed.ncbi.nlm.nih.gov/33421278/) | 2021 | Case report | European Journal of Neurology | SARS-CoV-2 感染後發生抗 MuSK 型重症肌無力 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-03376 | MESTINON TAB 60MG | 單一成分 | A. MENARINI HONG KONG LIMITED | 有效 |
| HK-03386 | MESTINON TAB 10MG | 單一成分 | A. MENARINI HONG KONG LIMITED | 有效 |
| HK-56949 | JM-PYRIDOSTIGMINE TAB 10MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-56950 | JM-PYRIDOSTIGMINE TAB 60MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-58081 | MESTINON TAB 60MG | 單一成分 | A. MENARINI HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

香港已有 Pyridostigmine Bromide 單一成分許可證，市場狀態為已上市，所列許可證皆為有效。許可證明細由程式另行產生，本報告不重複列出。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何臨床試驗，且文獻未直接針對「週邊神經系統自體免疫疾病」這一預測疾病本身進行研究，依規則證據等級僅能判為 L5。
- 雖然機轉上與神經肌肉接合處疾病相符，高分預測合理，但效果僅為症狀性，且在部分亞型（如抗 MuSK 型）可能無效或有害。

**若要推進需要：**
- 明確界定預測疾病所指的具體亞型（如重症肌無力、藍伯-伊頓症候群、自體免疫自主神經節病變），並搜尋直接針對該疾病的對照研究
- 取得香港仿單的警語、禁忌與核准適應症資料
- 補齊作用機轉資料（DrugBank）
- 評估各亞型的療效與風險，特別是抗 MuSK 型的安全性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Pryidostigmine Bromide (pyridostigmine bromide) prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=beda905e-005a-439d-ac74-92db4e269780) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Pryidostigmine Bromide (pyridostigmine bromide) prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=beda905e-005a-439d-ac74-92db4e269780) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

