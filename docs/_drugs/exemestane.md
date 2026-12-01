---
layout: default
title: Exemestane
parent: 僅模型預測 (L5)
nav_order: 360
evidence_level: L5
indication_count: 7
monitor_inn: "EXEMESTANE"
predicted_indications: ["antithrombin deficiency type 2", "amenorrhea (disease)", "factor 5 excess with spontaneous thrombosis", "heparin cofactor 2 deficiency", "thrombophilia", "migraine disorder", "migraine with brainstem aura"]
last_modified_at: 2026-11-24
description: "Exemestane：預測新適應症為第 2 型抗凝血酶缺乏症 (antithrombin deficiency type 2)（證據等級 L5）。原適應症：目前許可證資料未提供核准適應症文字"
---

# Exemestane
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## Exemestane：從乳癌內分泌治療到第 2 型抗凝血酶缺乏症的預測評估
{: .text-alpha }

> 說明：本報告以預測分數最高的前列項目為基礎，主要焦點為排名第 1 的預測；排名第 2 項（閉經）是唯一有文獻的項目，一併討論。

## 一句話總結

Exemestane 是一種類固醇型芳香環轉化酶抑制劑，會降低體內雌激素。
TxGNN 模型預測它可能對**第 2 型抗凝血酶缺乏症 (antithrombin deficiency type 2)** 有效（排名第 1），但目前**沒有任何臨床試驗或文獻**支持，屬於純模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 目前許可證資料未提供核准適應症文字 |
| 預測新適應症 | 第 2 型抗凝血酶缺乏症 (antithrombin deficiency type 2) |
| TxGNN 預測分數 | 0.9983 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Exemestane 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「乳癌細胞的生長可能依賴雌激素。芳香酶是停經前及停經後婦女體內將雄激素轉化為雌激素的主要酵素。[…] Exemestane 是一種不可逆的類固醇類芳香酶去活化劑，其結構與天然受質 androstenedione 相關。」英文原文："Breast cancer cell growth may be estrogen-dependent. Aromatase is the principal enzyme that converts androgens to estrogens both in pre- and postmenopausal women. […] Exemestane is an irreversible, steroidal aromatase inactivator, structurally related to the natural substrate androstenedione."（[DailyMed: Aromasin (exemestane) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cf066b7a-032a-416c-8d40-15ba581423e3)，版本日期 2025-12-24；查閱日期 2026-11-19）。根據已知資訊，Exemestane 是類固醇型芳香環轉化酶抑制劑，會降低雌激素生成。

第 2 型抗凝血酶缺乏症源自 SERPINC1 基因缺陷，影響的是凝血因子抑制功能。Exemestane 對抗凝血酶功能沒有已知的直接作用。理論上，較低的雌激素暴露或許能減少與雌激素相關的血栓風險，但這只是推測，沒有證據支持。因此這項預測的合理性很低，高分來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，並非生物學證據。

其他排名前列的預測（因子 5 過量伴自發性血栓、肝素輔因子 2 缺乏症、血栓形成傾向、偏頭痛等）同樣沒有臨床試驗或文獻。

**關於排名第 2 的「閉經」：** 找到 5 篇文獻，但內容都是乳癌患者接受內分泌治療時的卵巢功能恢復、卵巢抑制與雌二醇監測。閉經在這些研究中是治療相關的狀態或指標，不是 Exemestane 所要治療的疾病，因此關聯是間接的，也可能反映副作用或混雜因素。這些文獻沒有直接研究「以 Exemestane 治療閉經」，所以不構成對該預測的直接證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

第 1 名預測（第 2 型抗凝血酶缺乏症）目前無相關文獻。

下表為排名第 2 預測（閉經）的間接相關文獻，僅供背景參考：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [23108951](https://pubmed.ncbi.nlm.nih.gov/23108951/) | 2013 | 世代研究 | Annals of Oncology | 探討化療引起閉經的乳癌患者，由 tamoxifen 改用 exemestane 後的卵巢功能恢復發生率與預測因子 |
| [26178334](https://pubmed.ncbi.nlm.nih.gov/26178334/) | 2015 | Review | Oncology (Williston Park) | 討論停經前荷爾蒙受體陽性早期乳癌中卵巢抑制的角色 |
| [26951320](https://pubmed.ncbi.nlm.nih.gov/26951320/) | 2016 | Review | Journal of Clinical Oncology | 以病例探討接受卵巢抑制的乳癌女性是否需要監測雌二醇 |
| [31379370](https://pubmed.ncbi.nlm.nih.gov/31379370/) | 2019 | Review | Recenti Progressi in Medicina | LHRH 類似物在停經前乳癌治療中的現行角色 |
| [28118723](https://pubmed.ncbi.nlm.nih.gov/28118723/) | 2016 | Review | Klinicka Onkologie | 停經後乳癌患者使用芳香環轉化酶抑制劑及副作用的處理 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65667 | AROMAPLEX TABLETS 25MG | 單一成分 | LSB (HK) LIMITED | 有效 |
| HK-46969 | AROMASIN TAB 25MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-62482 | EXEMESTANE STADA TABLETS 25MG | 單一成分 | STADA PHARMACEUTICALS (ASIA) LIMITED | 有效 |
| HK-61725 | EXEMESTANE NORMON FILM-COATED TABLETS 25MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-65012 | ACCORD EXEMESTANE TABLETS 25MG | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

## 細胞毒性

Exemestane 為荷爾蒙（內分泌）療法的抗腫瘤藥物，並非傳統細胞毒性化療藥物。

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 荷爾蒙／內分泌治療（芳香環轉化酶抑制劑），非傳統細胞毒性藥物 |
| 骨髓抑制風險 | 低 |
| 致吐性分級 | 低 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，其中中度等級包括 Dexamethasone 與 Troglitazone；其餘多數（如 Pantoprazole、Omeprazole、Metformin、Simvastatin、Morphine 等）嚴重度等級未明。

其他警語與禁忌症資料，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 排名第 1 的預測只有模型分數，沒有任何臨床試驗或文獻，也無合理的機轉連結，證據等級為 L5。
- 排名第 2 的閉經相關文獻僅描述治療相關狀態，並未研究 Exemestane 對該疾病的療效，不足以支持推進。

**若要推進需要：**
- 取得 Exemestane 的作用機轉資料，並評估與抗凝血酶功能是否存在可驗證的生物學連結
- 取得香港衛生署仿單的核准適應症、警語與禁忌症
- 進行前臨床或機轉研究，確認任何直接針對該疾病的療效訊號
- 在無任何直接證據前，不建議投入臨床開發

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Aromasin (exemestane) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cf066b7a-032a-416c-8d40-15ba581423e3) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

