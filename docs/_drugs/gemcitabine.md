---
layout: default
title: Gemcitabine
parent: 僅模型預測 (L5)
nav_order: 411
evidence_level: L5
indication_count: 8
monitor_inn: "GEMCITABINE"
predicted_indications: ["rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "villoglandular endometrial endometrioid adenocarcinoma", "endometrial mixed adenocarcinoma", "endometrial mucinous adenocarcinoma", "cervical mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "mucin-rich endometrial endometrioid adenocarcinoma"]
last_modified_at: 2026-11-24
description: "Gemcitabine：預測新適應症為直腸黏液腺癌 (rectum mucinous adenocarcinoma)（證據等級 L5）。香港藥劑製品註冊：20 張（有效 18 張）"
---

# Gemcitabine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Gemcitabine: 直腸黏液腺癌 (rectum mucinous adenocarcinoma)
{: .text-alpha }

## 一句話總結

Gemcitabine 是一種核苷類似物抗腫瘤藥，知識圖譜中記錄的使用方向為卵巢癌及相關卵巢腫瘤。
TxGNN 模型預測它可能對**直腸黏液腺癌 (Rectum Mucinous Adenocarcinoma)** 有效，但此預測目前**沒有任何臨床試驗或文獻**直接支持，僅屬模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 直腸黏液腺癌 (rectum mucinous adenocarcinoma) |
| TxGNN 預測分數 | 0.9977 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 18 張／共 20 張） |
| 許可證數 | 20 張（有效 18 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Gemcitabine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Gemcitabine 可殺死正在進行 DNA 合成的細胞，並阻斷細胞通過 G1/S 期交界的進程。Gemcitabine 經核苷激酶代謝為二磷酸（dFdCDP）及三磷酸（dFdCTP）核苷。」英文原文："Gemcitabine kills cells undergoing DNA synthesis and blocks the progression of cells through the G1/S-phase boundary. Gemcitabine is metabolized by nucleoside kinases to diphosphate (dFdCDP) and triphosphate (dFdCTP) nucleosides."（[DailyMed: Avgemsi (gemcitabine) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e11eeff7-bcaf-4bf1-8da8-88138e01af84)，版本日期 2026-07-27；查閱日期 2026-11-19）。Gemcitabine 屬於核苷類似物，一般認為透過抑制 DNA 合成發揮細胞毒性，理論上可能對消化道黏液腺癌有作用。

卵巢癌與直腸黏液腺癌同屬腺癌類腫瘤，其中卵巢癌也有黏液性亞型。這是模型預測的依據之一，但本次整理的資料中沒有針對直腸黏液腺癌的研究，因此上述關聯僅是推測。

其他排名較前的預測（如結腸黏液腺癌、子宮內膜混合腺癌）也屬同一類黏液／腺癌型態，顯示模型傾向於將 gemcitabine 的活性外推到此類腫瘤。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

以下列出 5 張主要許可證：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-41786 | GEMZAR FOR INJ 200MG | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-41787 | GEMZAR FOR INJ 1G | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-62671 | DBL GEMCITABINE INJECTION 1G/26.3ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-62670 | DBL GEMCITABINE INJECTION 200MG/5.3ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-64298 | GEMITA POWDER FOR SOLUTION FOR INFUSION 1G | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 20 張）。

<!-- licenses:end -->

---

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（核苷類似物抗代謝藥） |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | 全血球計數（CBC）、肝腎功能 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

請參考原廠仿單的警語與注意事項。

---

## 安全性考量

- **知識圖譜中記錄的禁忌關聯**（非仿單內容）：腎臟疾病、肝臟疾病、膽囊疾病、血小板減少、白血球減少、貧血（含巨球性貧血）、感染性疾病、間質性肺病、溶血性尿毒症候群（含典型）、膿輸尿管。
- **藥物交互作用**：資料庫共收錄 100 筆，以下為部分範例：
  - 中度：Naltrexone
  - 輕度：Levofloxacin
  - 等級未確定：Calcitriol、Doxycycline、Pantoprazole、Glimepiride、Morphine、Metformin、Omeprazole 等

仿單層級的警語與禁忌資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅有模型分數，沒有直接研究直腸黏液腺癌的臨床試驗或文獻，證據等級為 L5。
- 香港許可證資料未提供核准適應症文字，仿單安全性資料也缺漏，目前不足以支持推進。

**若要推進需要：**
- 取得香港衛生署仿單，確認核准適應症、警語與禁忌
- 補充詳細作用機轉資料
- 搜尋 gemcitabine 用於直腸或大腸黏液腺癌的臨床試驗與文獻
- 評估黏液性亞型是否對 gemcitabine 有特定反應
- 若啟動研究，需規劃骨髓抑制與腎肝功能的監測計畫

**補充（其他預測適應症）：** 子宮內膜混合腺癌與子宮內膜黏液腺癌各有部分婦科腫瘤的間接研究（回溯性研究、Phase II 試驗），但並非針對各自亞型，建議列為後續研究問題，而非立即推進。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Avgemsi (gemcitabine) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e11eeff7-bcaf-4bf1-8da8-88138e01af84) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

