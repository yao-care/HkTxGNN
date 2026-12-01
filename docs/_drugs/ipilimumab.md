---
layout: default
title: Ipilimumab
parent: 僅模型預測 (L5)
nav_order: 481
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "IPILIMUMAB"
predicted_indications: ["choroideremia"]
description: "Ipilimumab：預測新適應症為脈絡膜缺失症 (choroideremia)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Ipilimumab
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

## Ipilimumab: 脈絡膜缺失症 (choroideremia)
{: .text-alpha }

## 一句話總結

Ipilimumab 是一種 CTLA-4 免疫檢查點抑制抗體，原本用於轉移性黑色素瘤。
TxGNN 模型預測它可能對**脈絡膜缺失症 (Choroideremia)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，這項預測僅屬模型推論。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 脈絡膜缺失症 (choroideremia) |
| TxGNN 預測分數 | 0.9906 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ipilimumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「CTLA-4 是 T 細胞活性的負向調節因子。Ipilimumab 是一種單株抗體，可與 CTLA-4 結合，並阻斷 CTLA-4 與其配體 CD80/CD86 之間的交互作用。研究顯示，阻斷 CTLA-4 可增強 T 細胞的活化及增生，包括腫瘤浸潤性效應 T 細胞的活化及增生。」英文原文："CTLA-4 is a negative regulator of T-cell activity. Ipilimumab is a monoclonal antibody that binds to CTLA-4 and blocks the interaction of CTLA-4 with its ligands, CD80/CD86. Blockade of CTLA-4 has been shown to augment T-cell activation and proliferation, including the activation and proliferation of tumor infiltrating T-effector cells."（[DailyMed: Yervoy (ipilimumab) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2265ef30-253e-11df-8a39-0800200c9a66)，版本日期 2026-08-20；查閱日期 2026-11-19）。已知 ipilimumab 是 CTLA-4 阻斷抗體，透過解除 T 細胞活化的抑制來增強抗腫瘤免疫，這個機轉在黑色素瘤中已獲證實。

然而，脈絡膜缺失症是一種遺傳性視網膜退化疾病，由 CHM (REP1) 基因功能喪失所致，並非由免疫檢查點機制驅動。阻斷 CTLA-4 無法合理地修正這個根本缺陷，兩個適應症之間也看不出機轉上的關聯。

此外，ipilimumab 引發的全身性免疫活化有眼部免疫相關不良反應的風險（例如葡萄膜炎），對正在退化的視網膜可能有害。因此，這項高分預測的分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-63495 | YERVOY CONCENTRATE FOR SOLUTION FOR INFUSION 200MG/40ML | 單一成分 | BRISTOL-MYERS SQUIBB PHARMA (HK) LTD | 有效 |
| HK-63494 | YERVOY CONCENTRATE FOR SOLUTION FOR INFUSION 50MG/10ML | 單一成分 | BRISTOL-MYERS SQUIBB PHARMA (HK) LTD | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單一成分製劑。

<!-- review:begin hk-lic-20261201s-ipilimumab-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證皆為單一成分、有效狀態。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-ipilimumab-1 -->

---

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 免疫治療（CTLA-4 免疫檢查點抑制劑），非傳統細胞毒性藥物 |
| 監測項目 | 免疫相關不良反應：大腸炎、肝炎、內分泌病變、葡萄膜炎 |

骨髓抑制風險、致吐性分級與處置防護等資訊，請參考原廠仿單的警語與注意事項。

---

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，以下為部分重點。
  - **嚴重 (Major)**：多種抗凝血藥物，包括 apixaban、betrixaban、bivalirudin、dalteparin、desirudin、edoxaban、argatroban、danaparoid。
  - **中度 (Moderate)**：多種皮質類固醇（hydrocortisone、triamcinolone、dexamethasone、betamethasone、budesonide、prednisolone、prednisone）、metronidazole、tinidazole、naltrexone、rosuvastatin、simvastatin。

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 這項預測沒有臨床試驗或文獻支持，且脈絡膜缺失症的致病機轉與 CTLA-4 阻斷沒有合理關聯。
- 藥物的眼部免疫風險可能對退化視網膜不利，不建議推進。

**補充觀察：**

**若要推進需要：**
- 脈絡膜缺失症的任何機轉或前臨床證據，以支持 CTLA-4 阻斷的合理性
- 完整的作用機轉資料
- 眼部免疫相關不良反應（如葡萄膜炎）的風險評估
- 香港原廠仿單的警語與禁忌症資料

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Yervoy (ipilimumab) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2265ef30-253e-11df-8a39-0800200c9a66) |
| 2026-12-01 | 「兩張皆單一成分、有效」→「上表所列皆為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

