---
layout: default
title: Heparin Sodium
parent: 僅模型預測 (L5)
nav_order: 514
evidence_level: L5
indication_count: 2
drugbank_id: DB01109
monitor_inn: "Heparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive", "primary release disorder of platelets"]
last_modified_at: 2026-12-22
description: "Heparin Sodium：預測新適應症為因蛋白質 C 缺乏所致之血栓傾向，體染色體隱性 (thrombophilia due to protein C deficiency, autosomal recessive)（證據等級 L5）。香港藥劑製品註冊：28 張（有效 27 張）"
---

# Heparin Sodium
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

## Heparin Sodium: 因蛋白質 C 缺乏所致之血栓傾向，體染色體隱性 (thrombophilia due to protein C deficiency, autosomal recessive)
{: .text-alpha }

## 一句話總結

Heparin Sodium 是一種抗凝血劑，在香港已有多張許可證。
TxGNN 模型預測它可能對**因蛋白質 C 缺乏所致之血栓傾向，體染色體隱性 (thrombophilia due to protein C deficiency, autosomal recessive)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 因蛋白質 C 缺乏所致之血栓傾向，體染色體隱性 (thrombophilia due to protein C deficiency, autosomal recessive) |
| TxGNN 預測分數 | 0.9929 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 27 張／共 28 張） |
| 許可證數 | 28 張（有效 27 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Heparin Sodium 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Heparin 與天然存在的血漿蛋白抗凝血酶 III 交互作用，誘導其發生構形改變，從而顯著增強抗凝血酶 III 的絲胺酸蛋白酶活性，進而抑制參與凝血最終序列的活化凝血因子，特別是 Xa 及 IIa。少量 heparin 可抑制第 Xa 因子，較大量則可抑制凝血酶（第 IIa 因子）。」英文原文："Heparin interacts with the naturally occurring plasma protein, antithrombin III, to induce a conformational change, which markedly enhances the serine protease activity of antithrombin III, thereby inhibiting the activated coagulation factors involved in the closing sequence, particularly Xa and IIa. Small amounts of heparin inhibit Factor Xa, and larger amounts inhibit thrombin (Factor IIa)."（[DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e)，版本日期 2026-11-24；查閱日期 2026-12-22）。根據已知的藥理知識，Heparin 會增強抗凝血酶的活性，進而抑制凝血酶與第 Xa 因子。

蛋白質 C 缺乏會使身體失去一部分天然抗凝血能力，造成高凝血狀態。從機轉上看，Heparin 的抗凝血作用有可能抵銷這種失衡，這是模型給出高分的合理推測。

但請注意，這條機轉連結目前僅來自模型預測。本報告所整理的資料中，沒有任何臨床試驗或文獻驗證 Heparin 用於此疾病，因此不能視為已有證據。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

## 香港上市資訊

香港共有 28 張許可證，其中 23 張為有效的單一成分製劑、27 張為有效的複方製劑，1 張已註銷。以下列出 5 張主要的單一成分許可證（本地資料未記載核准適應症與劑型）：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-10765 | HEPARIN (LEO) INJ 1000U/ML | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-15279 | HEPARIN INJ 5000 IU/ML (LEO) | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-25113 | LIOTON 1000 GEL 1000IU/G | 單一成分 | A. MENARINI HONG KONG LIMITED | 有效 |
| HK-27748 | MULTIPARIN INJ 1000 UNITS/ML | 單一成分 | LUEN CHEONG HONG LTD | 有效 |
| HK-27750 | MULTIPARIN INJ 5000 UNITS/ML | 單一成分 | LUEN CHEONG HONG LTD | 有效 |

上表列出其中 5 張（共 28 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
預測分數雖高（0.9929），但沒有任何臨床試驗或文獻直接研究 Heparin 用於此疾病，證據等級僅為 L5。在補足實證與安全性資料之前，不建議推進。

**若要推進需要：**
- 取得詳細的作用機轉資料（MOA）
- 取得香港仿單的警語與禁忌資料，完成安全性篩選
- 搜尋並評估 Heparin 用於重度蛋白質 C 缺乏症的臨床試驗與文獻（包括病例報告與觀察性研究）
- 確認所需給藥途徑與現有製劑（注射劑）是否相符

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

