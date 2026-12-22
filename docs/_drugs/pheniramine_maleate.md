---
layout: default
title: Pheniramine Maleate
parent: 僅模型預測 (L5)
nav_order: 814
evidence_level: L5
indication_count: 1
drugbank_id: DB01620
monitor_inn: "Pheniramine"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-12-23
description: "Pheniramine Maleate：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：5 張（有效 5 張）"
---

# Pheniramine Maleate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Pheniramine Maleate: 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Pheniramine Maleate 在香港以複方製劑的成分形式上市，屬於第一代烷基胺類 H1 抗組織胺。
TxGNN 模型預測它可能對**鼻腔疾病 (nasal cavity disease)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9928 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Pheniramine Maleate 作用機轉（非官方翻譯）：「組織胺 H1 受體拮抗劑」。英文原文："Histamine H1 receptor antagonist"（[ChEMBL CHEMBL1653 (pheniramine maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1653)，CC BY-SA 3.0；查閱日期 2026-12-22）。以下根據一般藥理知識（非本次整理資料所提供）說明：Pheniramine 是第一代烷基胺類 H1 受體拮抗劑（反向促效劑），同時具有抗膽鹼作用。阻斷 H1 受體，理論上可減輕組織胺介導的鼻部症狀，例如打噴嚏、搔癢與流鼻水；抗膽鹼作用也可能減少鼻腔分泌物。

不過，這個機轉推論主要適用於過敏性鼻炎等組織胺相關的鼻部狀況。「鼻腔疾病」是很廣的類別，還包括感染性、結構性、非過敏性發炎及腫瘤性疾病，抗組織胺的機轉並不涵蓋這些情況。因此，這項預測目前只能視為方向性的假說，需要先縮小到具體的疾病亞型，才能進一步評估。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-17005 | NAPHCON-A OPHTH SOLN | 複方 | ALCON HONG KONG LTD | 有效 |
| HK-50058 | FORTOLIN NITE TAB | 複方 | FORTUNE PHARMACAL COMPANY LIMITED | 有效 |
| HK-51135 | NAZORIN EYE DROPS | 複方 | WELL FAVOURED LTD | 有效 |
| HK-66127 | FORTOLIN DAY & NIGHT TABLETS | 複方 | FORTUNE PHARMACAL COMPANY LIMITED | 有效 |
| HK-67341 | REDISIL EYE DROPS | 複方 | WELL FAVOURED LTD | 有效 |

<!-- licenses:end -->

目前這 5 張許可證均為含 Pheniramine 的複方製劑，且皆為有效狀態，沒有單一成分製劑的許可證。複方製劑的許可證不能用來說明單一成分 Pheniramine 的核准情形。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這項預測只有模型分數（0.9928），沒有任何直接研究「鼻腔疾病」的臨床試驗或文獻，證據等級為 L5。
- 作用機轉資料與仿單安全性資料都缺漏，而且「鼻腔疾病」範圍過廣，目前無法判斷實際適用的族群。

**若要推進需要：**
- 補齊 DrugBank 的作用機轉資料。
- 取得香港衛生署仿單，確認警語與禁忌症。
- 把預測縮小到具體的鼻腔疾病（例如過敏性鼻炎），再搜尋相關的臨床試驗與文獻。
- 確認給藥途徑是否與目標疾病相容（目前現有許可證以眼用與口服複方為主，鼻腔用途的給藥途徑尚未評估）。
- 評估單一成分製劑或複方製劑用於此用途的可行性與合理性。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1653 (pheniramine maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1653) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1653 (pheniramine maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1653) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

