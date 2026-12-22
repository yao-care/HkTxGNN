---
layout: default
title: Pseudoephedrine Sulfate
parent: 僅模型預測 (L5)
nav_order: 888
evidence_level: L5
indication_count: 2
drugbank_id: DB00852
monitor_inn: "Pseudoephedrine"
predicted_indications: ["nasal cavity disease", "allergic urticaria"]
last_modified_at: 2026-12-22
description: "Pseudoephedrine Sulfate：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：91 張（有效 84 張）"
---

# Pseudoephedrine Sulfate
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

## Pseudoephedrine Sulfate: 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Pseudoephedrine Sulfate 是一種間接擬交感神經藥物，具有 α-腎上腺素受體促效作用。
TxGNN 模型預測它可能對**鼻腔疾病 (nasal cavity disease)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個預測，僅屬模型預測階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9975 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 84 張／共 91 張） |
| 許可證數 | 91 張（有效 84 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Pseudoephedrine Sulfate 作用機轉（非官方翻譯）：「正腎上腺素轉運體釋放劑」。英文原文："Norepinephrine transporter releasing agent"（[ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483)，CC BY-SA 3.0；查閱日期 2026-12-22）。根據藥理學常識，Pseudoephedrine 是間接擬交感神經藥物，透過 α-腎上腺素受體促效作用使鼻黏膜血管收縮，進而減輕黏膜腫脹與鼻塞。這在機轉上與鼻腔疾病相符，也與模型給出的高分一致。

不過需要留意：本地資料中沒有記錄原適應症，因此這項預測很可能只是重新發現藥物既有的鼻部減充血用途，而不是真正的新藥再利用機會。由於沒有試驗或文獻佐證，這個連結目前僅止於預測。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-21875 | ARTI-DRINE TAB 60MG | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-26333 | NEO-FED TAB 60MG | 單一成分 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 有效 |
| HK-28595 | SYNCODRIN TAB 60MG | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |
| HK-44057 | PSEUDOEPHEDRINE TAB 60MG | 單一成分 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |
| HK-44693 | LOGICIN SINUS TAB 60MG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |

上表列出其中 5 張（共 91 張）。

<!-- licenses:end -->

以上為單一成分的有效許可證（共 91 張許可證，其中單方有效 84 張、複方有效 84 張、已註銷 7 張），僅列出前 5 張。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這項預測僅來自模型（分數 0.9975），沒有任何針對鼻腔疾病的臨床試驗或文獻，證據等級為 L5。
- 預測很可能只是重新發現既有的減充血用途，缺乏作用機轉與安全性資料，現階段無法判斷其再利用價值。

**若要推進需要：**
- 補齊 DrugBank 的作用機轉資料
- 取得香港衛生署仿單的警語與禁忌症
- 確認本地許可證的核准適應症，判斷此預測是否只是既有用途
- 檢索針對鼻腔疾病的臨床試驗與文獻

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

