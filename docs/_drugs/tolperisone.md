---
layout: default
title: Tolperisone
parent: 僅模型預測 (L5)
nav_order: 888
drugbank_id: DB06264
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Tolperisone：預測新適應症為Laubry-Pezzi 症候群 (Laubry-Pezzi syndrome)（證據等級 L5）。原適應症：目前缺乏資料"
monitor_inn: "Tolperisone"
predicted_indications: ["Laubry-Pezzi syndrome", "Pierre Robin syndrome associated with a chromosomal anomaly", "genetic syndromic Pierre Robin syndrome", "partial deletion of the long arm of chromosome 7", "pulmonary valve disease", "orofacial clefting syndrome", "mitral valve disease", "heart disease", "disorder of fucoglycosan synthesis", "interventricular septum aneurysm"]
---

# Tolperisone
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## Tolperisone：從肌肉鬆弛治療到 Laubry-Pezzi 症候群（預測）
{: .text-alpha }

## 一句話總結

Tolperisone 是一種中樞作用型肌肉鬆弛劑，香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表。
TxGNN 模型預測它可能對 **Laubry-Pezzi 症候群 (Laubry-Pezzi syndrome)** 有效，但目前**沒有任何臨床試驗與相關文獻**支持，僅屬模型預測。

<!-- review:begin hk-lic-20261201s-tolperisone-1 -->

> **查核更正（2026-12-01）**：原文為「目前在香港已有一張有效許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-tolperisone-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 目前缺乏資料（香港許可證未載明核准適應症） |
| 預測新適應症 | Laubry-Pezzi 症候群 (Laubry-Pezzi syndrome) |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。根據已知資訊，Tolperisone 是中樞作用型肌肉鬆弛劑，一般認為其作用與阻斷電壓門控鈉通道及鈣通道有關。

Laubry-Pezzi 症候群是先天性心臟畸形（心室中隔缺損合併主動脈瓣脫垂），屬結構性病變。Tolperisone 的藥理作用與這類結構缺陷之間，目前**無法建立合理的機轉關聯**。0.9992 的高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，不代表生物學證據，也不代表實際療效。

排名前 10 的預測還包括 Pierre Robin 症候群相關疾病、染色體 7 長臂部分缺失、肺動脈瓣疾病、二尖瓣疾病、口顏面裂症候群、心臟病、岩藻糖聚醣合成異常及室中隔瘤，這些大多是先天性或結構性疾病，同樣沒有機轉依據，也沒有臨床試驗或有效的文獻證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

針對首位預測（Laubry-Pezzi 症候群）目前無相關文獻。

以下為其他排名預測中檢索到的間接文獻，皆不直接支持上述預測：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38513594](https://pubmed.ncbi.nlm.nih.gov/38513594/) | 2024 | 前臨床研究 | Biomed Pharmacother | Tolperisone 在帕金森氏症模型中，透過抑制 MMP-9 及下調 p38 MAPK、ERK1/2 訊號改善運動功能（非目標適應症） |
| [36128366](https://pubmed.ncbi.nlm.nih.gov/36128366/) | 2022 | 回顧 | RSC Advances | β-氨基酮化學回顧，Tolperisone 為此類結構，僅有化學結構上的關聯 |
| [30295205](https://pubmed.ncbi.nlm.nih.gov/30295205/) | 2018 | 病例/類型不明 | Kardiologiia | 慢性心衰竭患者使用雙重醛固酮受體阻斷的個案，與 Tolperisone 無明顯關聯，疑為檢索誤差 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-58152 | MUSOLAX F.C. TAB 150MG | 單一成分 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 有效 |

<!-- licenses:end -->

廠商：SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED（單方，狀態見上表）。

<!-- review:begin hk-lic-20261201s-tolperisone-2 -->

> **查核更正（2026-12-01）**：原文為「（單方、有效）。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-tolperisone-2 -->

---

<!-- review:begin hk-lf-20261225-tolperisone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Tolperisone 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | tolperisone hydrochloride | 1 |
| 註冊證持有商 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-tolperisone-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自 TxGNN 模型（深度學習）（證據等級 L5），沒有臨床試驗、沒有直接文獻，也無法建立機轉關聯。
- Laubry-Pezzi 症候群為結構性先天心臟缺陷，與 Tolperisone 的藥理作用不相符，現階段不建議投入資源。

**若要推進需要：**
- 補齊 Tolperisone 的作用機轉資料（如 DrugBank）。
- 取得香港衛生署仿單，確認核准適應症、警語及禁忌症。
- 若仍想探索，需先提出可驗證的機轉假說並進行前臨床研究。
- 可另行評估 Tolperisone 在神經退化性疾病（如帕金森氏症）方向的前臨床線索，但目前也只是初步發現。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前在香港已有一張有效許可證。…」→「香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「（單方、有效）。…」→「（單方，狀態見上表）。…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

