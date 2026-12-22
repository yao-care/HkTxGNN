---
layout: default
title: Desmopressin Acetate
parent: 僅模型預測 (L5)
nav_order: 306
evidence_level: L5
indication_count: 6
drugbank_id: DB00035
monitor_inn: "Desmopressin"
predicted_indications: ["congenital prothrombin deficiency", "inherited thrombophilia", "Glanzmann thrombasthenia", "primary release disorder of platelets", "Scott syndrome", "flood factor deficiency"]
last_modified_at: 2026-12-22
description: "Desmopressin Acetate：預測新適應症為先天性凝血酶原缺乏症 (congenital prothrombin deficiency)（證據等級 L5）。香港藥劑製品註冊：14 張（有效 14 張）"
---

# Desmopressin Acetate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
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

## Desmopressin Acetate: 先天性凝血酶原缺乏症 (congenital prothrombin deficiency)
{: .text-alpha }

## 一句話總結

Desmopressin Acetate 是一種合成的加壓素類似物，在香港已有多張單一成分許可證。
TxGNN 模型預測它可能對**先天性凝血酶原缺乏症 (congenital prothrombin deficiency)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，且機轉上缺乏合理依據。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 先天性凝血酶原缺乏症 (congenital prothrombin deficiency) |
| TxGNN 預測分數 | 0.9970 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 14 張／共 14 張） |
| 許可證數 | 14 張（有效 14 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Desmopressin Acetate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Desmopressin acetate 可提高血友病及 I 型 von Willebrand 氏病患者血漿中第 VIII 因子活性的濃度。Desmopressin acetate 的抗利尿作用是透過刺激血管加壓素 2（V2）受體所介導，從而增加腎臟對水分的再吸收，因而減少尿液生成。Desmopressin acetate 是一種用於治療中樞性尿崩症的抗利尿激素替代激素。」英文原文："Desmopressin acetate increases plasma levels of factor VIII activity in patients with hemophilia and von Willebrand's disease Type I. The antidiuretic effects of desmopressin acetate are mediated by stimulation of vasopressin 2 (V2) receptors, thereby increasing water re-absorption in the kidney, and hence reducing urine production. Desmopressin acetate is a replacement hormone for antidiuretic hormone in the treatment of central diabetes insipidus."（[DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244)，版本日期 2022-09-28；查閱日期 2026-12-22）。就已知的藥理而言，Desmopressin 透過 V2 受體，促使血管內皮儲存的 von Willebrand 因子 (VWF) 與第 VIII 凝血因子釋放入血。

然而，凝血酶原（第 II 凝血因子）的血中濃度並不會因此上升。目前沒有已知機轉能讓 Desmopressin 改善凝血酶原缺乏。此疾病的標準治療是凝血酶原複合濃縮物。

因此，0.9970 的高預測分數在機轉上缺乏支持，較可能是出血性疾病節點之間網絡鄰近性造成的假象，不宜視為真正的藥物再利用機會。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-32872 | MINIRIN INJ 4MCG/ML | 單一成分 | FERRING PHARMACEUTICALS LTD | 有效 |
| HK-37370 | MINIRIN TAB 0.2MG | 單一成分 | FERRING PHARMACEUTICALS LTD | 有效 |
| HK-37371 | MINIRIN TAB 0.1MG | 單一成分 | FERRING PHARMACEUTICALS LTD | 有效 |
| HK-38155 | OCTOSTIM INJ 15UG/ML | 單一成分 | FERRING PHARMACEUTICALS LTD | 有效 |
| HK-54452 | MINIRIN MELT ORAL LYOPHILISATE 60MCG | 單一成分 | FERRING PHARMACEUTICALS LTD | 有效 |

上表列出其中 5 張（共 14 張）。

<!-- licenses:end -->

本地資料中共有 14 張有效的單一成分許可證，上表僅列出其中 5 張。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有針對先天性凝血酶原缺乏症的臨床試驗或文獻，證據等級僅為 L5（模型預測）。
- 機轉上，Desmopressin 提升的是 VWF 與第 VIII 因子，無法補足凝血酶原，因此高分數缺乏生物學支持。

**若要推進需要：**
- 取得 Desmopressin 完整的作用機轉資料（MOA）。
- 取得香港衛生署核准仿單中的警語與禁忌症。
- 以系統性文獻回顧確認是否存在任何凝血酶原缺乏症使用 Desmopressin 的病例或機轉證據。
- 若無新的機轉或臨床證據，不建議投入進一步研究資源。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

