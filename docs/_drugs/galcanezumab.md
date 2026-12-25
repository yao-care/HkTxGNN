---
layout: default
title: Galcanezumab
parent: 僅模型預測 (L5)
nav_order: 408
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "GALCANEZUMAB"
predicted_indications: ["heparin cofactor 2 deficiency", "antithrombin deficiency type 2", "factor 5 excess with spontaneous thrombosis"]
description: "Galcanezumab：預測新適應症為肝素輔因子 II 缺乏症 (heparin cofactor 2 deficiency)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 1 張）"
---

# Galcanezumab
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

## Galcanezumab: 肝素輔因子 II 缺乏症 (heparin cofactor 2 deficiency)
{: .text-alpha }

## 一句話總結

Galcanezumab 是一種針對 CGRP（降鈣素基因相關胜肽）的單株抗體，原本用於預防偏頭痛。
TxGNN 模型預測它可能對**肝素輔因子 II 缺乏症 (Heparin Cofactor 2 Deficiency)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 肝素輔因子 II 缺乏症 (heparin cofactor 2 deficiency) |
| TxGNN 預測分數 | 0.9950 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 2 張） |
| 許可證數 | 2 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Galcanezumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Galcanezumab-gnlm是一種人源化單株抗體，可與降鈣素基因相關胜肽（CGRP）配體結合，並阻斷其與受體的結合。」英文原文："Galcanezumab-gnlm is a humanized monoclonal antibody that binds to calcitonin gene-related peptide (CGRP) ligand and blocks its binding to the receptor."（[DailyMed: Emgality (galcanezumab-gnlm) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33a147be-233a-40e8-a55e-e40936e28db0)，版本日期 2026-06-05；查閱日期 2026-11-19）。根據已知資訊，Galcanezumab 是人源化單株抗體，可中和 CGRP，用於偏頭痛預防。

肝素輔因子 II 缺乏症是一種血栓傾向疾病，起因是絲胺酸蛋白酶抑制劑 SERPIND1 的活性下降，導致抑制凝血酶的能力不足。CGRP 訊號傳遞並不已知會調控肝素輔因子 II 或凝血酶抑制，因此**目前找不到可信的機轉連結**。

TxGNN 模型（深度學習）給出的高分（0.9950）可能反映模型從相關疾病間學到的相似性，而非生物學上的理由。同一藥物排名前三的預測（肝素輔因子 II 缺乏症、抗凝血酶缺乏症第 2 型、因子 V 過量伴自發性血栓）都屬於血栓傾向疾病，顯示這可能是模型學到的疾病相似性所造成的系統性假象，而非各自獨立的生物訊號。CGRP 雖有血管擴張作用，但與凝血抑制因子缺乏無關。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66579 | EMGALITY SOLUTION FOR INJECTION IN PREFILLED PEN 120MG/1ML | 單一成分 | ELI LILLY ASIA, INC. | 有效 |
| HK-66580 | EMGALITY SOLUTION FOR INJECTION IN PREFILLED SYRINGE 120MG/1ML | 單一成分 | ELI LILLY ASIA, INC. | 已註銷 |

<!-- licenses:end -->

兩張許可證皆為單一成分，各許可證狀態見上表，持有者為 ELI LILLY ASIA, INC.。

<!-- review:begin hk-lic-20261117-galcanezumab-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證皆為單一成分、有效狀態，」。已更正：HK-66580 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 2026-12-01 更新：拿掉寫死的許可證張數與狀態字樣，最新情況見本頁快速總覽與許可證表。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-galcanezumab-1 -->

---

<!-- review:begin hk-lf-20261225-galcanezumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Galcanezumab 在資料中有 2 項註冊，其中 1 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | galcanezumab | 1 |
| 註冊證持有商 | ELI LILLY ASIA, INC. | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-galcanezumab-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型計算（證據等級 L5），沒有任何臨床試驗或文獻佐證，且機轉上找不到合理連結。
- 三個預測適應症都屬血栓傾向疾病，高分很可能反映 TxGNN 模型（深度學習）從相關疾病間學到的相似性，而非生物學證據。

**若要推進需要：**
- 取得 Galcanezumab 的作用機轉資料（MOA）與香港仿單的警語、禁忌症
- 提出 CGRP 路徑與 SERPIND1／凝血抑制功能之間的機轉假說，並進行前臨床驗證
- 在有可信的生物學依據之前，不建議投入臨床開發資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「兩張許可證皆為單一成分、有效狀態，」→「兩張許可證皆為單一成分，其中 HK-66580 已註銷、另一張有效，」 | 更正（2026-12-01 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Emgality (galcanezumab-gnlm) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33a147be-233a-40e8-a55e-e40936e28db0) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

