---
layout: default
title: Sacituzumab Govitecan
parent: 僅模型預測 (L5)
nav_order: 794
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Sacituzumab Govitecan：預測新適應症為藥物引起的骨質疏鬆症 (Drug-induced Osteoporosis)（證據等級 L5）。原適應症：香港許可證未載明核准適應症"
monitor_inn: "Sacituzumab govitecan"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "diabetic cataract"]
---

# Sacituzumab Govitecan
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Sacituzumab govitecan：從（原適應症資料未提供）到藥物引起的骨質疏鬆症
{: .text-alpha }

## 一句話總結

Sacituzumab govitecan 是一種以 Trop-2 為標靶的抗體藥物複合體（ADC），搭載拓樸異構酶 I 抑制劑 SN-38，屬於細胞毒性抗腫瘤藥物。
TxGNN 模型預測它可能對**藥物引起的骨質疏鬆症 (Drug-induced Osteoporosis)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未載明核准適應症 |
| 預測新適應症 | 藥物引起的骨質疏鬆症 (Drug-induced Osteoporosis) |
| TxGNN 預測分數 | 0.9978 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Sacituzumab Govitecan 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Sacituzumab govitecan-hziy 為一種以 Trop-2 為標靶的抗體藥物複合體。Sacituzumab 為一種可辨識 Trop-2 的人源化抗體。小分子 SN-38 為一種拓樸異構酶 I 抑制劑，經由連接子以共價鍵與抗體相連。」英文原文："Sacituzumab govitecan-hziy is a Trop-2-directed antibody-drug conjugate. Sacituzumab is a humanized antibody that recognizes Trop-2. The small molecule, SN-38, is a topoisomerase I inhibitor, which is covalently attached to the antibody by a linker."（[DailyMed: Trodelvy (sacituzumab govitecan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=57a597d2-03f0-472e-b148-016d7169169d)，版本日期 2026-06-24；查閱日期 2026-11-19）。根據已知資訊，Sacituzumab govitecan 是 Trop-2 導向的 ADC，其 SN-38 酬載透過抑制拓樸異構酶 I 發揮細胞毒性。

**坦白說，這個預測在機轉上並不合理。** 此藥的骨髓抑制與腸胃道毒性特性，無法解釋對骨質流失有益。TxGNN 模型（深度學習）給出的高分（0.9978）可能反映模型學到的相關疾病之間的相似性，並非生物學或臨床證據。

其他排名靠前的預測（如糖尿病視網膜病變）同樣沒有試驗或文獻支持，其分數可能反映 TxGNN 模型（深度學習）學到的相關疾病之間的相似性，而非藥物特異性的生物學證據。對慢性、非致命性疾病而言，全身性細胞毒性藥物的風險也很可能大於任何推測的效益。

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
| HK-67599 | TRODELVY POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 180MG | 單一成分 | GILEAD SCIENCES HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

製造商：Gilead Sciences Hong Kong Limited（單方，狀態見上表）。

<!-- review:begin hk-lic-20261201s-sacituzumab_govitecan-1 -->

> **查核更正（2026-12-01）**：原文為「（單方，有效）。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-sacituzumab_govitecan-1 -->

---

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 抗體藥物複合體（ADC），酬載為拓樸異構酶 I 抑制劑 SN-38，屬細胞毒性藥物 |
| 骨髓抑制風險 | 高（預測資料指出具骨髓抑制毒性；詳細數據請參考原廠仿單） |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 建議監測 CBC（含分類）、肝腎功能；詳細項目請參考原廠仿單 |
| 處置防護 | 應依細胞毒性藥物處置規範操作 |

---

## 安全性考量

- **藥物交互作用**：已查得 40 筆交互作用，以下列出部分主要項目：
  - **Major（嚴重）**：Irinotecan、Deferiprone、Fostamatinib、Adalimumab、Apalutamide、Certolizumab pegol、Cladribine、Dacomitinib、Leflunomide、Natalizumab、Nilotinib、Ozanimod
  - **Moderate（中度）**：Alefacept、Alemtuzumab、Anakinra、Canakinumab、Dimethyl fumarate、Lorlatinib、Ocrelizumab、Omacetaxine mepesuccinate

  多數為免疫抑制劑或其他骨髓抑制藥物，合併使用時需特別留意感染與血球低下風險。

其餘警語與禁忌症資料，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 證據僅有模型預測（L5），無任何臨床試驗或文獻，且機轉上找不到合理連結。
- 這是一個有顯著全身毒性的細胞毒性藥物，用於非致命的慢性骨質疏鬆症，風險效益比不利。

**若要推進需要：**
- 取得 Sacituzumab govitecan 的作用機轉資料，並釐清其與骨代謝的任何可能關聯
- 取得香港仿單的警語、禁忌症與核准適應症
- 有前臨床或機轉研究顯示對骨質流失有益，再考慮後續評估
- 建議把資源轉向機轉上更合理、且有證據的候選藥物或適應症

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Trodelvy (sacituzumab govitecan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=57a597d2-03f0-472e-b148-016d7169169d) |
| 2026-12-01 | 「（單方，有效）。…」→「（單方，狀態見上表）。…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

