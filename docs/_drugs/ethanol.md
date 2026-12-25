---
layout: default
title: Ethanol
parent: 僅模型預測 (L5)
nav_order: 346
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Ethanol：預測新適應症為偏頭痛 (Migraine Disorder)（證據等級 L5）。原適應症：資料未載明"
monitor_inn: "ETHANOL"
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
---

# Ethanol
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Ethanol：從（原適應症未載明）到偏頭痛
{: .text-alpha }

## 一句話總結

Ethanol（乙醇）在香港以外用消毒/皮膚用溶液形式上市，但本次整理的資料中未載明其核准適應症。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效，但目前**沒有臨床試驗**，且文獻多指向乙醇是偏頭痛的**誘發因子**而非治療藥物，因此這個預測的可信度低。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明 |
| 預測新適應症 | 偏頭痛 (Migraine Disorder) |
| TxGNN 預測分數 | 0.9929 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。乙醇在香港的許可證多為含酒精的外用溶液（例如與 chlorhexidine 的複方溶液），原適應症也未載入資料中，因此無法建立與偏頭痛之間的藥理關聯。

現有文獻反而指向相反方向：乙醇代謝成乙醛後，會經由 CGRP 受體與 TRPA1 訊號在許旺細胞中引發小鼠眼眶周圍的機械性痛覺過敏（PMID 37101198），這被視為偏頭痛的誘發機轉。另有研究探討 ATP 敏感性鉀通道開啟與腦膜痛覺受器活化的關係（PMID 40785517）。

TxGNN 的高分（0.9929）較可能反映疾病-基因或疾病-路徑層面的關聯，而不是治療訊號。因此預測方向很可能不適合作為藥物再利用的依據。

另一個預測適應症「伴腦幹先兆的偏頭痛 (Migraine with Brainstem Aura)」（分數 0.9914）同樣沒有乙醇專屬的證據；檢索到的文獻多為基因關聯研究，以及其他藥物的試驗。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

下表僅列與乙醇相關度較高的文獻；多數其他檢索結果為其他藥物或基因研究，與乙醇無直接關係，因此未列入。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [36373782](https://pubmed.ncbi.nlm.nih.gov/36373782/) | 2022 | Review | Headache | 探討酒精與偏頭痛之間的複雜關係（酒精為已知誘發因子） |
| [37101198](https://pubmed.ncbi.nlm.nih.gov/37101198/) | 2023 | 前臨床（動物/機轉） | J Biomed Sci | 乙醇的代謝物乙醛經 CGRP 受體與 TRPA1 引發小鼠痛覺過敏，與偏頭痛相關 |
| [19486361](https://pubmed.ncbi.nlm.nih.gov/19486361/) | 2010 | 基因關聯研究 | Headache | 探討 ADH2 基因多型與偏頭痛風險的關聯 |
| [40785517](https://pubmed.ncbi.nlm.nih.gov/40785517/) | 2025 | 前臨床（機轉） | Cephalalgia | ATP 敏感性鉀通道開啟會活化腦膜痛覺受器，與偏頭痛起源相關 |
| [42153521](https://pubmed.ncbi.nlm.nih.gov/42153521/) | 2026 | 範圍性回顧 | Drug Alcohol Rev | 探討 CGRP 訊號在酒精使用障礙中的角色 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66686 | CHLORHEXIDINE SOLUTION 2% W/V IN ALCOHOL 70% V/V | 複方 | MARCHING PHARMACEUTICAL LIMITED | 有效 |
| HK-68185 | CARMUSTINE WAYMADE POWDER AND SOLVENT FOR CONCENTRATE FOR SOLUTION FOR INFUSION… | 複方 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-68201 | MARSEPT CUTANEOUS SOLUTION 2% W/V + 70% V/V | 複方 | MARCHING PHARMACEUTICAL LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-ethanol-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ethanol 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | chlorhexidine gluconate; ethanol | 2 |
| 有效成分組合（註冊名單原文） | carmustine; ethanol | 1 |
| 註冊證持有商 | MARCHING PHARMACEUTICAL LIMITED | 2 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 1 |
| 製劑類別 | 複方 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ethanol-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共收錄 100 筆交互作用，以下為其中部分範例：
  - **重大 (Major)**：Eluxadoline
  - **中度 (Moderate)**：Acarbose、Albiglutide、Acetohexamide、Alogliptin、乙醯水楊酸 (Aspirin)、Atropine、Bupropion、Canagliflozin、Dapagliflozin 等（多為降血糖藥與抗膽鹼藥）
  - **輕微 (Minor)**：Doxycycline、Cimetidine

其餘警語與禁忌症資料請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 證據等級僅為 L5，沒有任何臨床試驗，且現有機轉研究顯示乙醇是偏頭痛的誘發因子，預測方向很可能相反。
- TxGNN 高分不足以抵消這個反向證據，也找不到乙醇用於偏頭痛的支持性研究。

**若要推進需要：**
- 取得香港衛生署許可證的完整適應症與仿單（警語、禁忌症）
- 補充乙醇的作用機轉資料
- 有任何乙醇治療偏頭痛的人體或前臨床證據，才值得重新評估；否則建議不再投入資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

