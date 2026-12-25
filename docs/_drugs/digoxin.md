---
layout: default
title: Digoxin
parent: 僅模型預測 (L5)
nav_order: 276
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "DIGOXIN"
predicted_indications: ["Prinzmetal angina", "duodenal obstruction", "duodenal ulcer (disease)", "duodenogastric reflux", "hypoalphalipoproteinemia"]
description: "Digoxin：預測新適應症為變異型心絞痛 (Prinzmetal angina)（證據等級 L5）。香港藥劑製品註冊：4 張（有效 4 張）"
---

# Digoxin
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

## Digoxin: 變異型心絞痛 (Prinzmetal angina)
{: .text-alpha }

## 一句話總結

Digoxin（地高辛）是強心配醣體類藥物，原本用於心房顫動與毛地黃中毒相關適應症。
TxGNN 模型預測它可能對**變異型心絞痛 (Prinzmetal angina)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇**關聯性很低的文獻，實質證據非常薄弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 變異型心絞痛 (Prinzmetal angina) |
| TxGNN 預測分數 | 0.9981 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Digoxin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Digoxin的所有作用均透過其對Na-K ATPase的影響而介導。此酵素即「鈉幫浦」，負責將鈉離子移出細胞並將鉀離子移入細胞，以維持全身的細胞內環境。」英文原文："All of digoxin’s actions are mediated through its effects on Na-K ATPase. This enzyme, the “sodium pump,” is responsible for maintaining the intracellular milieu throughout the body by moving sodium ions out of and potassium ions into cells."（[DailyMed: Lanoxin (digoxin) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ec84cac-6ecc-43dc-8006-6ccc029e2707)，版本日期 2025-10-17；查閱日期 2026-11-19）。就已知藥理而言，Digoxin 抑制心肌細胞的 Na⁺/K⁺-ATPase，使細胞內鈣濃度上升，增強心肌收縮力並減慢房室結傳導，這是它用於心房顫動心率控制的基礎。

變異型心絞痛的成因是冠狀動脈痙攣，標準治療為鈣離子通道阻斷劑與硝酸鹽類。理論上，細胞內鈣上升可能促進血管平滑肌收縮，因此 Digoxin 不僅不太可能有幫助，還可能不利。

兩者同屬心血管疾病，這可能是模型給出高分的原因。此分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性（共同心血管關聯），而非生物學證據，也不代表真正的機轉關聯。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [10736610](https://pubmed.ncbi.nlm.nih.gov/10736610/) | 1999 | Review | Acta Physiol Pharmacol Bulg | 探討時辰藥理學對降血壓治療的影響，並未直接評估 Digoxin 對變異型心絞痛的療效 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-60869 | LANOXIN PAEDIATRIC ELIXIR 50MCG/ML | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-03798 | LANOXIN-PG TAB 0.0625MG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-03780 | LANOXIN TAB 0.25MG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-03795 | LANOXIN INJ 0.5MG/2ML | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-digoxin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Digoxin 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | digoxin | 4 |
| 註冊證持有商 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 4 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-digoxin-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（非仿單內容）：腎臟疾病、低鉀血症、高鈣血症、心肌梗塞、冠狀動脈血栓、肺心症、Wolff-Parkinson-White 症候群、病竇症候群、心室顫動、肥厚型心肌病變、房室傳導阻滯、黏液水腫與甲狀腺低下、心肌炎、縮窄性心包膜炎、限制型心肌病變等。其中多項為心臟缺血與傳導異常，與心絞痛族群高度重疊，需特別留意。
- **藥物交互作用**：共查得 100 筆，以下為部分範例：
  - 中度：Acarbose、Rabeprazole、Doxycycline、Epinephrine、Hydrocortisone、Metformin、Amphotericin B、Bupropion、Acetylsalicylic acid、Dexamethasone、Tetracycline
  - 輕度：Albiglutide、Hyoscyamine、Atropine、Glycopyrronium

## 結論與下一步

**決策：Hold**

**理由：**
- 證據等級僅 L5：沒有臨床試驗，唯一文獻與 Digoxin 無直接關聯。
- 機轉上並不支持（增加細胞內鈣可能加重血管痙攣），高分預測應視為模型假象。

**若要推進需要：**
- 補齊作用機轉資料與香港仿單的警語、禁忌資料
- 釐清 Digoxin 對冠狀動脈痙攣的實際影響（前臨床或機轉研究）
- 若仍要探索，需先有機轉層面的正向證據，再考慮臨床研究；否則建議將研究資源轉向其他候選

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lanoxin (digoxin) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ec84cac-6ecc-43dc-8006-6ccc029e2707) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

