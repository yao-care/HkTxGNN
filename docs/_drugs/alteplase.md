---
layout: default
title: Alteplase
parent: 僅模型預測 (L5)
nav_order: 44
evidence_level: L5
indication_count: 6
monitor_inn: "ALTEPLASE"
predicted_indications: ["heparin cofactor 2 deficiency", "congenital coronary artery anomaly", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "coronary stenosis"]
last_modified_at: 2026-11-24
description: "Alteplase：預測新適應症為肝素輔因子 2 缺乏症 (heparin cofactor 2 deficiency)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Alteplase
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

## Alteplase：組織型纖維蛋白溶酶原活化劑 → 肝素輔因子 2 缺乏症 (heparin cofactor 2 deficiency)
{: .text-alpha }

## 一句話總結

Alteplase 是一種重組組織型纖維蛋白溶酶原活化劑，屬於溶栓藥物。
TxGNN 模型預測它可能對**肝素輔因子 2 缺乏症 (heparin cofactor 2 deficiency)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 肝素輔因子 2 缺乏症 (heparin cofactor 2 deficiency) |
| TxGNN 預測分數 | 0.9972 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Alteplase 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Alteplase為一種酵素（絲胺酸蛋白酶），具有在纖維蛋白增強作用下將纖維蛋白溶酶原轉化為纖維蛋白溶酶的特性。在缺乏纖維蛋白的情況下，其僅產生有限的纖維蛋白溶酶原轉化。Alteplase會與血栓中的纖維蛋白結合，並將受困其中的纖維蛋白溶酶原轉化為纖維蛋白溶酶，從而啟動局部纖維蛋白溶解作用。」英文原文："Alteplase is an enzyme (serine protease) that has the property of fibrin-enhanced conversion of plasminogen to plasmin. It produces limited conversion of plasminogen in the absence of fibrin. Alteplase binds to fibrin in a thrombus and converts the entrapped plasminogen to plasmin, thereby initiating local fibrinolysis."（[DailyMed: Cathflo Activase (alteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=91ecdef2-95ff-42dd-a31c-c8a09cab3ad9)，版本日期 2026-01-20；查閱日期 2026-11-19）。Alteplase 屬於纖維蛋白溶酶原活化劑類藥物，一般而言，其作用是將纖維蛋白溶酶原轉化為纖維蛋白溶酶，進而溶解血栓。

肝素輔因子 2 缺乏症是一種遺傳性血栓傾向疾病。理論上，Alteplase 可用於處理此類患者發生的急性血栓事件，但它無法矯正根本的肝素輔因子 2 缺乏。

因此，這項預測目前只是計算模型的結果。針對此疾病沒有任何臨床試驗或文獻，機轉上的合理性也僅屬推論。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-37894 | ACTILYSE LYOPHILISED PDR FOR IV INJ 20MG | 單一成分 | BOEHRINGER INGELHEIM (HK) LTD | 有效 |
| HK-30511 | ACTILYSE LYOPHILISED PDR FOR IV INF 50MG | 單一成分 | BOEHRINGER INGELHEIM (HK) LTD | 有效 |

<!-- licenses:end -->

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆潛在交互作用，以下列出部分主要項目：
  - 重大（Major）：Deferasirox、Ibritumomab tiuxetan、Tositumomab、Abciximab、Acalabrutinib、Fondaparinux、Anisindione、Apixaban
  - 中度（Moderate）：Acetylsalicylic acid、Ibuprofen、Ketorolac、Fluvoxamine、Fosinopril、Aminocaproic acid、Aprotinin、Fenfluramine、Dexfenfluramine、Sibutramine

這些多為抗凝血、抗血小板或影響出血風險的藥物，與 Alteplase 合用時須特別留意出血風險。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
此預測僅來自模型，沒有任何臨床試驗或文獻直接研究肝素輔因子 2 缺乏症。Alteplase 只能處理急性血栓，無法矯正根本缺陷，且有出血風險，目前不建議推進。

**若要推進需要：**
- 針對肝素輔因子 2 缺乏症患者急性血栓事件使用 Alteplase 的臨床或病例資料
- 詳細的藥物作用機轉資料
- 原廠仿單中的警語與禁忌症資料
- 出血風險與藥物交互作用的評估計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Cathflo Activase (alteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=91ecdef2-95ff-42dd-a31c-c8a09cab3ad9) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

