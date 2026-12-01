---
layout: default
title: Lindane
parent: 僅模型預測 (L5)
nav_order: 533
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Lindane"
predicted_indications: ["cervical neuroblastoma", "benign neoplasm of tongue", "epiglottis neoplasm", "odontogenic cyst", "pre-malignant neoplasm", "benign neoplasm of hypopharynx", "schwannoma of jugular foramen", "cystic neoplasm", "benign neoplasm of buccal mucosa", "inner ear neoplasm"]
description: "Lindane：預測新適應症為頸部神經母細胞瘤 (cervical neuroblastoma)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Lindane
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

## Lindane: 頸部神經母細胞瘤 (cervical neuroblastoma)
{: .text-alpha }

## 一句話總結

Lindane（林丹）是一種外用殺體外寄生蟲藥物，原本用於治療疥瘡、頭蝨、陰蝨及蟎感染。
TxGNN 模型預測它可能對**頸部神經母細胞瘤 (Cervical Neuroblastoma)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅屬模型預測，且機轉上找不到合理關聯。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 頸部神經母細胞瘤 (cervical neuroblastoma) |
| TxGNN 預測分數 | 0.9991 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Lindane 作用機轉（非官方翻譯）：「GABA-A受體負向異位調節劑」。英文原文："GABA-A receptor negative allosteric modulator"（[ChEMBL CHEMBL15891 (lindane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL15891)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Lindane 是 GABA-A 受體（氯離子通道）拮抗劑，作為殺體外寄生蟲藥使用，其作用是干擾寄生蟲的神經傳導。

**坦白說，這個預測的合理性很低。** 目前找不到 GABA-A 氯離子通道拮抗作用與神經母細胞瘤之間的機轉關聯。0.9991 的分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。

此外，Lindane 已知有神經毒性（可能引發癲癇）和致癌性疑慮（IARC 將其歸類為對人類致癌，與非何杰金氏淋巴瘤相關），用於腫瘤情境在原則上並不適當。

其他排名前 10 的預測（良性舌腫瘤、會厭腫瘤、牙源性囊腫、癌前病變、下咽良性腫瘤、頸靜脈孔神經鞘瘤、囊性腫瘤、頰黏膜良性腫瘤、內耳腫瘤）同樣為 L5、無任何試驗或文獻，也都沒有可建立的機轉關聯，建議一併維持 Hold。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-45872 | PMS-LINDANE LOTION 1% | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-45088 | PMS-LINDANE SHAMPOO 1% | 單一成分 | TRENTON-BOMA LTD | 有效 |

<!-- licenses:end -->

## 安全性考量

- **知識圖譜中的禁忌疾病**（來自知識圖譜關聯，非仿單內容）：癲癇、肝硬化、異位性皮膚炎、乾癬、類乾癬、物質濫用/依賴、皮膚疾病、光化性角化症、脂漏性角化症。
- **藥物交互作用**：共查得 100 筆，以下為部分範例。
  - 重大 (Major)：Bupropion、Iopamidol、Iohexol
  - 中度 (Moderate)：Morphine、Levofloxacin、Metoclopramide、Promethazine、Ephedrine、Phentermine、Sibutramine 等
- **其他已知風險**：神經毒性（癲癇發作）、全身吸收及致癌性疑慮。

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測僅來自模型分數，沒有臨床試驗、文獻或機轉支持（L5）。
- Lindane 的神經毒性與致癌性疑慮使其在腫瘤適應症的風險效益比不利，不建議推進。

**若要推進需要：**
- 取得香港衛生署仿單的警語與禁忌資料，並補齊 MOA 資料
- 提出神經母細胞瘤的生物學假說，並進行前臨床研究（細胞或動物模型）驗證
- 完成神經毒性與致癌性的完整風險評估
- 評估給藥途徑的可行性（現有劑型為外用，不適用於腫瘤治療）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL15891 (lindane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL15891) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

