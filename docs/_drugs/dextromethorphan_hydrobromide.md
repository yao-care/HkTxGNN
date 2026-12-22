---
layout: default
title: Dextromethorphan Hydrobromide
parent: 僅模型預測 (L5)
nav_order: 320
evidence_level: L5
indication_count: 5
drugbank_id: DB00514
monitor_inn: "Dextromethorphan"
predicted_indications: ["nasal cavity disease", "faucial diphtheria", "trigeminal autonomic cephalalgia", "cervical disc degenerative disorder", "allergic urticaria"]
last_modified_at: 2026-12-22
description: "Dextromethorphan Hydrobromide：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：129 張（有效 128 張）"
---

# Dextromethorphan Hydrobromide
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

## Dextromethorphan Hydrobromide: 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Dextromethorphan Hydrobromide 是一種中樞性止咳成分，在香港有多張單方與複方製劑許可證。
TxGNN 模型預測它可能對**鼻腔疾病 (nasal cavity disease)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 128 張／共 129 張） |
| 許可證數 | 129 張（有效 128 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Dextromethorphan Hydrobromide 作用機轉（非官方翻譯）：「Sigma阿片類受體激動劑；谷氨酸[NMDA]受體亞基epsilon 1拮抗劑」。英文原文："Sigma opioid receptor agonist; Glutamate [NMDA] receptor subunit epsilon 1 antagonist"（[ChEMBL CHEMBL1201461 (dextromethorphan polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201461)，CC BY-SA 3.0；查閱日期 2026-12-22）。就已知的藥理知識而言，dextromethorphan 是 NMDA 受體拮抗劑與 sigma-1 受體促效劑，主要作用於中樞神經系統以抑制咳嗽反射。

本報告所整理的資料中，沒有任何內容能把這些作用連結到鼻腔病變。「鼻腔疾病」本身是涵蓋範圍很廣的類別，也使預測結果較難解讀。

TxGNN 分數很高（0.9998），但這只是模型的預測，沒有任何臨床試驗或文獻佐證，因此不足以支持進一步的臨床推論。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

香港共有 129 張相關許可證，其中單方有效 128 張、複方有效 128 張、已註銷 1 張。以下為其中 5 張單方有效許可證：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-05420 | NEO-DEX TAB 15MG | 單一成分 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 有效 |
| HK-06489 | PUSIRAN TAB 15MG | 單一成分 | ATLANTIC PHARMACEUTICAL LIMITED | 有效 |
| HK-08160 | DEXTROPHAN TAB 15MG | 單一成分 | MEYER PHARMACEUTICALS LTD | 有效 |
| HK-08542 | DEXTROPHEN TAB 15MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-11847 | DEXTROMETHORPHAN HBR TAB 25MG | 單一成分 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 有效 |

上表列出其中 5 張（共 129 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測的鼻腔疾病沒有任何臨床試驗或文獻支持，也缺乏作用機轉上的連結，證據等級僅為 L5。
- 高分來自模型預測，尚不足以支持推進。

**若要推進需要：**
- 補充 dextromethorphan 的作用機轉資料，並針對鼻腔疾病進行系統性文獻回顧。
- 釐清「鼻腔疾病」所指的具體疾病，例如鼻炎或鼻竇炎，以便設計可驗證的假說。
- 取得香港衛生署核准仿單，確認警語、禁忌與藥物交互作用，完成安全性初篩。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1201461 (dextromethorphan polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201461) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

