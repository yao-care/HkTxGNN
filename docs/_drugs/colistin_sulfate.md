---
layout: default
title: Colistin Sulfate
parent: 僅模型預測 (L5)
nav_order: 269
evidence_level: L5
indication_count: 10
drugbank_id: DB00803
monitor_inn: "Colistin"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "infective urethral stricture", "paratyphoid fever", "sinusitis", "chronic rhinosinusitis", "chronic ethmoidal sinusitis"]
last_modified_at: 2026-12-22
description: "Colistin Sulfate：預測新適應症為創傷後血管炎 (postinfectious vasculitis)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Colistin Sulfate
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

## Colistin Sulfate: 創傷後血管炎 (postinfectious vasculitis)
{: .text-alpha }

## 一句話總結

Colistin Sulfate 是多黏菌素類抗菌藥物，主要作用於革蘭氏陰性菌。
TxGNN 模型預測它可能對**創傷後血管炎 (postinfectious vasculitis)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個預測，僅為模型推論。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 創傷後血管炎 (postinfectious vasculitis) |
| TxGNN 預測分數 | 0.9991 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Colistin Sulfate 作用機轉（非官方翻譯）：「細胞外膜抑制劑」。英文原文："Cell outer membrane inhibitor"（[ChEMBL CHEMBL6067482 (colistin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL6067482)，CC BY-SA 3.0；查閱日期 2026-12-22）。根據已知資訊，Colistin 屬於多黏菌素類，能破壞革蘭氏陰性菌的外膜，是針對細菌感染的抗菌藥物，並無已確立的免疫調節機轉。

感染後血管炎通常是感染後的免疫反應所引起，病原體清除後仍會持續。抗菌藥物不太可能作用於這類免疫介導的病程，因此兩者之間的關聯目前只能視為推測。

此外，Colistin 具有腎毒性與神經毒性，用於免疫介導的血管病變時，安全性疑慮大於潛在效益。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-63662 | COLISTIN POWDER FOR SOLUTION FOR INJECTION 150MG | 單一成分 | ATLANTIC PHARMACEUTICAL LIMITED | 有效 |

上表列出其中 1 張（共 2 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

可補充說明：依現有機轉判斷，Colistin 的腎毒性與神經毒性是此預測最主要的疑慮。

## 結論與下一步

**決策：Hold**

**理由：**
本預測僅來自模型分數，沒有試驗或文獻佐證，且藥理機轉與疾病的免疫介導特性不符，加上藥物本身的腎毒性與神經毒性，風險明顯高於可預期的效益。

**若要推進需要：**
- 取得 Colistin 的作用機轉資料，釐清是否存在任何與血管炎相關的免疫調節作用
- 取得香港仿單的警語與禁忌症資料，完成安全性篩選
- 進行文獻與試驗的系統性檢索，確認是否有直接研究感染後血管炎的證據
- 若無任何直接證據，不建議投入進一步開發資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL6067482 (colistin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL6067482) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL6067482 (colistin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL6067482) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

