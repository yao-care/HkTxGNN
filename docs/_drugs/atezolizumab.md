---
layout: default
title: Atezolizumab
parent: 僅模型預測 (L5)
nav_order: 79
evidence_level: L5
indication_count: 6
monitor_inn: "Atezolizumab"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
last_modified_at: 2026-11-24
description: "Atezolizumab：預測新適應症為子宮韌帶腺癌 (uterine ligament adenocarcinoma)（證據等級 L5）。香港藥劑製品註冊：4 張（有效 4 張）"
---

# Atezolizumab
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

## Atezolizumab：PD-L1 免疫檢查點抑制劑 → 子宮韌帶腺癌 (uterine ligament adenocarcinoma)
{: .text-alpha }

## 一句話總結

Atezolizumab 是一種單株抗體藥物，屬於 PD-L1 免疫檢查點抑制劑類別。
TxGNN 模型預測它可能對**子宮韌帶腺癌 (uterine ligament adenocarcinoma)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個預測，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 子宮韌帶腺癌 (uterine ligament adenocarcinoma) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Atezolizumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「PD-L1可表達於腫瘤細胞及／或腫瘤浸潤免疫細胞上，並可促成腫瘤微環境中抗腫瘤免疫反應的抑制。PD-L1與T細胞及抗原呈現細胞上的PD-1及B7.1受體結合，會抑制細胞毒性T細胞活性、T細胞增殖及細胞激素產生。[…] Atezolizumab是一種單株抗體，可與PD-L1結合，並阻斷其與PD-1及B7.1受體兩者的交互作用。」英文原文："PD L1 may be expressed on tumor cells and/or tumor infiltrating immune cells and can contribute to the inhibition of the anti-tumor immune response in the tumor microenvironment. Binding of PD L1 to the PD 1 and B7.1 receptors found on T cells and antigen presenting cells suppresses cytotoxic T-cell activity, T-cell proliferation and cytokine production. […] Atezolizumab is a monoclonal antibody that binds to PD L1 and blocks its interactions with both PD 1 and B7.1 receptors."（[DailyMed: Tecentriq (atezolizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa682c9-a312-4932-9831-f286908660ee)，版本日期 2026-10-13；查閱日期 2026-11-19）。根據藥物類別，Atezolizumab 為抗 PD-L1 抗體，推測其作用在於阻斷 PD-L1 與受體的結合，恢復 T 細胞對腫瘤的活性。

婦科腺癌可能表現 PD-L1，因此從機轉上推測，PD-L1 阻斷有可能適用於子宮韌帶腺癌。但這只是未經驗證的推論，且無法與原始機轉資料核對。

需要強調的是，針對此疾病本身，目前沒有任何臨床試驗或文獻。TxGNN 分數是模型輸出，不能視為療效證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66613 | TECENTRIQ CONCENTRATE FOR SOLUTION FOR INFUSION 840MG/14ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-66341 | TECENTRIQ CONCENTRATE FOR SOLUTION FOR INFUSION 1200MG/20ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-65567 | TECENTRIQ CONCENTRATE FOR SOLUTION FOR INFUSION 1200MG/20ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |

上表列出其中 3 張（共 4 張）。

<!-- licenses:end -->

上表所列許可證均為單一成分製劑，持證商為 ROCHE HONG KONG LIMITED。

<!-- review:begin hk-lic-20261201s-atezolizumab-1 -->

> **查核更正（2026-12-01）**：原文為「三張許可證均為單一成分製劑，目前皆為有效狀態，持證商為 ROCHE HONG KONG LIMITED。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-atezolizumab-1 -->

## 細胞毒性

Atezolizumab 為免疫治療（PD-L1 抑制劑），並非傳統細胞毒性藥物。請參考原廠仿單的警語與注意事項。

## 安全性考量

- **藥物交互作用**：本次資料共記錄 75 項交互作用，以下為部分代表：
  - 嚴重（Major）：Adalimumab、Baricitinib、卡介苗（BCG，Tice 株活抗原）
  - 中度（Moderate）：多種皮質類固醇（Hydrocortisone、Prednisone、Dexamethasone、Methylprednisolone 等）、Azathioprine、Alemtuzumab、Anakinra、破傷風類毒素疫苗、炭疽疫苗等

整體而言，與免疫抑制劑、皮質類固醇及活性疫苗併用時需特別留意。其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 子宮韌帶腺癌目前沒有任何直接的臨床試驗或文獻，TxGNN 分數 0.9993 僅為模型預測，證據等級為 L5。
- 作用機轉資料與仿單安全性資料皆缺漏，無法進一步評估。

**若要推進需要：**
- 取得詳細的作用機轉資料，確認與此疾病的機轉關聯
- 取得香港衛生署仿單中的警語與禁忌症
- 搜尋並評估子宮韌帶腺癌的相關病例報告、PD-L1 表現資料及早期臨床研究
- 評估此罕見腫瘤是否有可行的臨床試驗設計與病人來源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tecentriq (atezolizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa682c9-a312-4932-9831-f286908660ee) |
| 2026-12-01 | 「三張均單一成分、皆有效」→「上表所列均為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

