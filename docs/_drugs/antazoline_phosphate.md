---
layout: default
title: Antazoline Phosphate
parent: 僅模型預測 (L5)
nav_order: 75
evidence_level: L5
indication_count: 3
drugbank_id: DB08799
monitor_inn: "Antazoline"
predicted_indications: ["recalcitrant atopic dermatitis", "IgE responsiveness, atopic", "nasal cavity disease"]
last_modified_at: 2026-12-22
description: "Antazoline Phosphate：預測新適應症為頑固性異位性皮膚炎 (recalcitrant atopic dermatitis)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Antazoline Phosphate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Antazoline Phosphate: 頑固性異位性皮膚炎 (recalcitrant atopic dermatitis)
{: .text-alpha }

## 一句話總結

Antazoline Phosphate 是第一代 H1 組織胺受體拮抗劑，在香港以複方眼藥水形式上市。
TxGNN 模型預測它可能對**頑固性異位性皮膚炎 (recalcitrant atopic dermatitis)** 有效，
但目前**沒有臨床試驗和文獻**支持，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 頑固性異位性皮膚炎 (recalcitrant atopic dermatitis) |
| TxGNN 預測分數 | 0.9971 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Antazoline Phosphate 作用機轉（非官方翻譯）：「組織胺 H1 受體拮抗劑」。英文原文："Histamine H1 receptor antagonist"（[ChEMBL CHEMBL1200550 (antazoline phosphate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200550)，CC BY-SA 3.0；查閱日期 2026-12-22）。依一般藥理學知識，Antazoline 屬乙二胺類第一代 H1 受體拮抗劑，可阻斷組織胺與 H1 受體結合，理論上能緩解組織胺介導的搔癢。

不過，頑固性異位性皮膚炎的主要病理是第 2 型發炎（IL-4/IL-13）、皮膚屏障功能受損，以及非組織胺途徑的搔癢。抗組織胺藥物在這類病人身上療效有限，最多只能作為症狀緩解，無法改變疾病本身。

TxGNN 的高分（0.9971）只是計算上的預測，沒有任何臨床試驗或文獻佐證，因此目前不能視為療效證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-51055 | OPSA-HIS STERILE EYE DROPS | 複方 | NIDOWAY INVESTMENT LTD | 有效 |
| HK-61047 | ALLERGOPOS EYE DROPS | 複方 | REICH PHARM LIMITED | 有效 |

<!-- licenses:end -->

以上兩張許可證皆為複方產品，目前均為有效狀態。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
目前僅有模型預測，沒有任何直接針對頑固性異位性皮膚炎的臨床試驗或文獻。從機轉看，抗組織胺最多只能緩解部分搔癢，難以處理此疾病的核心病理，因此暫不建議推進。

**若要推進需要：**
- 針對頑固性異位性皮膚炎進行系統性文獻與臨床試驗檢索
- 補充作用機轉資料（MOA）
- 取得香港仿單的警語與禁忌資料，進行安全性篩選
- 釐清是否有適合皮膚病的給藥途徑，因為本地現有產品均為眼藥水
- 與現有的第 2 型發炎標靶療法比較，評估其可能的定位

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200550 (antazoline phosphate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200550) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200550 (antazoline phosphate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200550) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

