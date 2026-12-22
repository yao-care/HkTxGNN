---
layout: default
title: Triprolidine Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 1080
evidence_level: L5
indication_count: 5
drugbank_id: DB00427
monitor_inn: "Triprolidine"
predicted_indications: ["nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "recalcitrant atopic dermatitis", "IgE responsiveness, atopic"]
last_modified_at: 2026-12-22
description: "Triprolidine Hydrochloride：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：39 張（有效 37 張）"
---

# Triprolidine Hydrochloride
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

## Triprolidine Hydrochloride: 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Triprolidine Hydrochloride 是第一代 H1 抗組織胺藥物。
TxGNN 模型預測它可能對**鼻腔疾病 (nasal cavity disease)** 有效。
目前**沒有直接研究此疾病的臨床試驗或文獻**，這項預測僅來自模型分數。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9983 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 37 張／共 39 張） |
| 許可證數 | 39 張（有效 37 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Triprolidine Hydrochloride 作用機轉（非官方翻譯）：「組織胺 H1 受體拮抗劑」。英文原文："Histamine H1 receptor antagonist"（[ChEMBL CHEMBL3188034 (triprolidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3188034)，CC BY-SA 3.0；查閱日期 2026-12-22）。Triprolidine 屬於第一代 H1 抗組織胺，這類藥物阻斷組織胺受體，可減少組織胺介導的鼻部症狀，例如流鼻水、鼻塞與打噴嚏。因此，從藥理類別推論，它用於鼻腔相關症狀在機轉上是合理的。

不過，「鼻腔疾病」是涵蓋範圍很廣的分類，不是單一明確的疾病。TxGNN 分數很高，但那只是模型預測，沒有任何臨床試驗或文獻支持。本地資料中也沒有記載許可證的適應症文字，因此無法判斷這項預測是反映既有用途，還是真正的新用途，這一點目前無法確認。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-39992 | TRIPROLIDINE HCL CAP 2.5MG (UNITED LAB) | 單一成分 | THE UNITED LABORATORIES LTD | 有效 |
| HK-50191 | TRIPROLIDINE HYDROCHLORIDE | 單一成分 | SUNRISE TRADING CO | 有效 |
| HK-53400 | TRIPROLIDINE HYDROCHLORIDE | 單一成分 | SUNRISE TRADING CO | 有效 |
| HK-22201 | ACTIMEX SYRUP | 複方 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-22305 | ACTIMEX TAB | 複方 | JEAN-MARIE PHARMACAL CO LTD | 有效 |

上表列出其中 5 張（共 39 張）。

<!-- licenses:end -->

本藥在香港的市場狀態為**已上市**，目前有效的許可證同時包含單方與複方製劑，其中複方製劑佔多數，另有少數許可證已註銷。複方製劑的許可證不能用來說明 Triprolidine 單方的核准或上市情形。本地資料未記載各許可證的核准適應症文字。完整許可證清單由系統程式另行產生。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這項預測只有模型分數，沒有任何直接研究鼻腔疾病的臨床試驗或文獻，證據等級為 L5。
- 預測疾病的範圍過於籠統，作用機轉資料與安全性資料也都缺漏，目前不足以推進評估。

**若要推進需要：**
- 補齊作用機轉（MOA）資料，確認受體層級的作用。
- 取得香港衛生署的藥品仿單，確認警語、禁忌與核准適應症。
- 把「鼻腔疾病」細化為具體疾病（例如過敏性鼻炎、感冒相關鼻塞），再檢索對應的臨床試驗與文獻。
- 確認這項預測是否只是既有用途的重述，而非真正的新用途。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL3188034 (triprolidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3188034) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL3188034 (triprolidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3188034) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

