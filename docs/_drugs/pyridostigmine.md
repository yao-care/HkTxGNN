---
layout: default
title: Pyridostigmine
parent: 僅模型預測 (L5)
nav_order: 748
drugbank_id: DB00545
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Pyridostigmine"
predicted_indications: ["autoimmune disease of peripheral nervous system", "disease of receptor activity", "hypersplenism (disease)", "atypical hemolytic-uremic syndrome with B factor anomaly"]
description: "Pyridostigmine：預測新適應症為Autoimmune disease of peripheral nervous system（證據等級 L5）。香港藥劑製品註冊：6 張（有效 6 張）"
---

# Pyridostigmine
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

## Pyridostigmine: Autoimmune disease of peripheral nervous system
{: .text-alpha }

## 一句話總結

Pyridostigmine 是可逆性乙醯膽鹼酯酶抑制劑，原本用於重症肌無力及神經肌肉接合部疾病。
目前**無臨床試驗登記**，僅有 **3 篇文獻**（1 篇回顧、1 篇個案報告、1 篇世代研究）。此預測本質上屬於原適應症的亞型，並非真正的新適應症。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Autoimmune disease of peripheral nervous system |
| TxGNN 預測分數 | 0.9975 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Proceed with Guardrails |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Pyridostigmine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Pyridostigmine bromide口服溶液可抑制膽鹼酯酶對乙醯膽鹼的破壞，從而使神經衝動更順暢地通過神經肌肉接合處傳遞。Pyridostigmine是neostigmine（Prostigmine TM ）的類似物，但在某些具臨床意義的方面與其不同；例如，pyridostigmine的特點為作用持續時間較長，且胃腸道副作用較少。」英文原文："Pyridostigmine bromide oral solution inhibits the destruction of acetylcholine by cholinesterase and thereby permits freer transmission of nerve impulses across the neuromuscular junction. Pyridostigmine is an analog of neostigmine (Prostigmine TM ), but differs from it in certain clinically significant respects; for example, pyridostigmine is characterized by a longer duration of action and fewer gastrointestinal side effects."（[DailyMed: Pryidostigmine Bromide (pyridostigmine bromide) prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=beda905e-005a-439d-ac74-92db4e269780)，版本日期 2022-09-07；查閱日期 2026-11-19）。不過 Pyridostigmine 屬於可逆性乙醯膽鹼酯酶抑制劑，可增加神經肌肉接合部突觸間的乙醯膽鹼，是乙醯膽鹼受體 (AChR) 抗體陽性重症肌無力的標準症狀治療。

胸腺增生是 AChR 抗體陽性重症肌無力的常見表現型，因此這項預測屬於原適應症的亞型，並非真正的藥物再利用。

需特別注意：在 MuSK 抗體陽性的患者，膽鹼酯酶抑制劑常耐受性不佳或效果有限。文獻中「MuSK 陽性合併胸腺增生」的個案報告，不能視為療效證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [25683765](https://pubmed.ncbi.nlm.nih.gov/25683765/) | 2015 | Cohort | Journal of Neurology | 回顧 39 例非胸腺瘤晚發型重症肌無力患者，分析胸腺切除後 2 年預後 |
| [34225443](https://pubmed.ncbi.nlm.nih.gov/34225443/) | 2021 | Review | Molecular Medicine Reports | 重症肌無力的基因體、表現型與表觀遺傳回顧，涵蓋自體抗體機轉 |
| [18053719](https://pubmed.ncbi.nlm.nih.gov/18053719/) | 2008 | Case report | Neuromuscular Disorders | MuSK 陽性重症肌無力合併胸腺增生，以垂頭症候群為主要表現（不支持 Pyridostigmine 療效） |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-03376 | MESTINON TAB 60MG | 單一成分 | A. MENARINI HONG KONG LIMITED | 有效 |
| HK-03386 | MESTINON TAB 10MG | 單一成分 | A. MENARINI HONG KONG LIMITED | 有效 |
| HK-56949 | JM-PYRIDOSTIGMINE TAB 10MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-67155 | PYRINON TABLETS 60MG | 單一成分 | CHEMILL PHARMA LIMITED | 有效 |
| HK-56950 | JM-PYRIDOSTIGMINE TAB 60MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

上表未列的另有 HK-58081（MESTINON TAB 60MG），同為單方製劑。

<!-- review:begin hk-lic-20261201s-pyridostigmine-1 -->

> **查核更正（2026-12-01）**：原文為「此外尚有 HK-58081（MESTINON TAB 60MG），共 6 張有效單方許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-pyridostigmine-1 -->

---

<!-- review:begin hk-lf-20261225-pyridostigmine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Pyridostigmine 在資料中有 6 項註冊，其中 6 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | pyridostigmine bromide | 6 |
| 註冊證持有商 | A. MENARINI HONG KONG LIMITED | 3 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 2 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 1 |
| 製劑類別 | 單一成分 | 6 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-pyridostigmine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**：腎臟疾病、輸尿管積膿、氣喘（含內因性及過敏性氣喘）、泌尿道阻塞。此資料來自知識圖譜，並非仿單內容。
- **藥物交互作用**：共查得 78 筆，以下為部分中度交互作用：
  - 皮質類固醇：氫化可體松、潑尼松、潑尼松龍、地塞米松、倍他米松、曲安奈德、布地奈德
  - 抗膽鹼藥物：阿托品、東莨菪鹼、hyoscyamine、glycopyrronium、dicyclomine、propantheline、trospium 等
  - 胺基糖苷類抗生素：新黴素、卡那黴素、巴龍黴素

其餘仿單警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- Pyridostigmine 是 AChR 抗體陽性重症肌無力的標準症狀治療，胸腺增生為其常見亞型，機轉上合理且已在香港上市。
- 但針對此亞型的直接證據有限（無臨床試驗，文獻僅 3 篇且無對照研究），且 MuSK 陽性患者可能反應不佳。

**若要推進需要：**
- 確認患者抗體型別（AChR 或 MuSK），MuSK 陽性者不宜預期療效
- 取得香港衛生署核准適應症文字與仿單的警語、禁忌資料
- 針對氣喘、腎病、泌尿道阻塞患者及併用類固醇或抗膽鹼藥物者，建立安全性監測計畫
- 補充詳細的作用機轉資料

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Pryidostigmine Bromide (pyridostigmine bromide) prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=beda905e-005a-439d-ac74-92db4e269780) |
| 2026-12-01 | 「另有 HK-58081，共 6 張有效單方」→「上表未列的另有 HK-58081」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

