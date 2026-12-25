---
layout: default
title: Parecoxib
parent: 中證據等級 (L3-L4)
nav_order: 667
evidence_level: L3
indication_count: 3
last_modified_at: 2026-11-24
description: "Parecoxib：預測新適應症為偏頭痛 (Migraine Disorder)（證據等級 L3）。原適應症：資料缺漏"
monitor_inn: "PARECOXIB"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "pulmonary hypertension"]
---

# Parecoxib
{: .fs-9 }

證據等級: **L3** | 預測適應症: **3** 個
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

## Parecoxib：從疼痛處置（原適應症資料缺漏）到偏頭痛
{: .text-alpha }

## 一句話總結

Parecoxib 是一種可注射的選擇性 COX-2 抑制劑，在香港已有注射劑型上市，但本次整理的資料中沒有收載原核准適應症的文字。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效，目前有 **1 篇臨床研究**（2011 年、與 triptan 類藥物比較的先導研究）支持，另有數篇前臨床文獻佐證機轉，**尚無已登記的臨床試驗**。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料缺漏（香港許可證未提供適應症文字） |
| 預測新適應症 | 偏頭痛 (Migraine Disorder) |
| TxGNN 預測分數 | 0.9955 |
| 證據等級 | L3（僅有 1 篇設計待確認的先導臨床研究，採保守分級） |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold（列為研究問題，待全文確認後再評估） |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Parecoxib 作用機轉（非官方翻譯）：「環氧合酶-2 抑制劑」。英文原文："Cyclooxygenase-2 inhibitor"（[ChEMBL CHEMBL1206690 (parecoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1206690)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知藥理，Parecoxib 是 valdecoxib 的前驅藥物，而 valdecoxib 是選擇性 COX-2 抑制劑。

偏頭痛的病理與 COX-2 依賴的前列腺素 (PGE2) 合成有關，後者會促進神經性發炎、三叉神經敏感化與 CGRP 釋放。因此抑制 COX-2 在機轉上有合理性，高 TxGNN 分數（0.9955）與此方向一致。

需要注意的是，直接的人體證據目前只有一篇 2011 年的先導研究，其設計（是否隨機）與樣本數尚無法確認。

另外，預測清單中的其他項目證據更弱：
- **伴腦幹先兆的偏頭痛**（分數 0.9946）：無專屬試驗或文獻，高分可能只反映與偏頭痛的本體論關聯，建議 Hold。
- **肺高壓**（分數 0.9909）：唯一文獻是新生仔豬敗血症模型，結果為 parecoxib 未抑制血栓素合成，屬中性或負面發現，且 COX-2 抑制劑有心血管疑慮，建議 Hold。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [21996647](https://pubmed.ncbi.nlm.nih.gov/21996647/) | 2011 | 臨床研究（先導研究，設計待確認） | Clinical Neuropharmacology | 比較口服速溶 rizatriptan 10 mg、靜脈輸注 parecoxib 40 mg 與皮下注射 sumatriptan 對急性偏頭痛發作的效果 |
| [16492237](https://pubmed.ncbi.nlm.nih.gov/16492237/) | 2006 | 前臨床（大鼠） | Headache | 探討 parecoxib 對三叉神經血管活化模型中腦膜血漿蛋白外滲與 c-fos 表現的影響 |
| [21394197](https://pubmed.ncbi.nlm.nih.gov/21394197/) | 2011 | 前臨床（大鼠三叉神經節細胞） | PLoS One | IL-1β 刺激 COX-2 依賴的 PGE2 合成與 CGRP 釋放，支持 COX 參與偏頭痛機轉 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-58234 | DYNASTAT POWDER AND SOLVENT FOR SOL FOR INJ 40MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-68735 | PARECOXIB-AFT POWDER FOR SOLUTION FOR INJECTION 40MG | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-50467 | DYNASTAT POWDER FOR INJ 40MG/VIAL | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-parecoxib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Parecoxib 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | parecoxib (as sodium) | 3 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 2 |
| 註冊證持有商 | DKSH HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-parecoxib-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

另外，本次整理的資料中，與其他藥物的交互作用查詢無結果。COX-2 抑制劑一般需留意心血管風險，這一點在肺高壓的預測項目中也被提及，後續評估時應納入。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 偏頭痛有合理的機轉依據與一篇直接的臨床研究，但該研究設計與樣本數尚未確認，且沒有登記的臨床試驗，證據不足以直接推進。
- 其他三個預測適應症證據更薄弱或呈中性，不建議推進。

**若要推進需要：**
- 取得 PMID 21996647 全文，確認研究設計、樣本數與主要結果
- 補充香港仿單的核准適應症、警語與禁忌症
- 補充作用機轉資料（DrugBank）
- 評估心血管與腎臟風險是否適合偏頭痛族群
- 如全文結果正向，規劃對照 triptan 或傳統 NSAID 的隨機對照試驗，並確認注射給藥途徑是否符合偏頭痛急性處置情境

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1206690 (parecoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1206690) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

