---
layout: default
title: Metoprolol Tartrate
parent: 僅模型預測 (L5)
nav_order: 681
evidence_level: L5
indication_count: 6
drugbank_id: DB00264
monitor_inn: "Metoprolol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "chronic pulmonary heart disease", "trichotillomania"]
last_modified_at: 2026-12-23
description: "Metoprolol Tartrate：預測新適應症為惡性高血壓腎病 (malignant hypertensive renal disease)（證據等級 L5）。香港藥劑製品註冊：35 張（有效 33 張）"
---

# Metoprolol Tartrate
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

## Metoprolol Tartrate: 惡性高血壓腎病 (malignant hypertensive renal disease)
{: .text-alpha }

## 一句話總結

Metoprolol Tartrate 是 β1 選擇性腎上腺素受體阻斷劑，在香港已有多張上市許可證。
TxGNN 模型預測它可能對**惡性高血壓腎病 (malignant hypertensive renal disease)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 惡性高血壓腎病 (malignant hypertensive renal disease) |
| TxGNN 預測分數 | 0.9991 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 33 張／共 35 張） |
| 許可證數 | 35 張（有效 33 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Metoprolol Tartrate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Metoprolol 是一種β1選擇性（心臟選擇性）腎上腺素受體阻斷劑。然而，此優先作用並非絕對，在較高血漿濃度下，metoprolol 亦會抑制主要位於支氣管及血管肌肉組織的β2腎上腺素受體。」英文原文："Metoprolol is a beta 1 -selective (cardioselective) adrenergic receptor blocking agent. This preferential effect is not absolute, however, and at higher plasma concentrations, metoprolol also inhibits beta 2 -adrenoreceptors, chiefly located in the bronchial and vascular musculature."（[DailyMed: Lopressor (metoprolol tartrate) prescribing information, Validus Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0283bc9d-6998-493a-824a-d4c85f704111)，版本日期 2023-09-14；查閱日期 2026-12-22）。根據已知資訊，Metoprolol 屬於 β1 選擇性腎上腺素受體拮抗劑，可降低心率、心輸出量與腎素釋放，因此在機轉上具有降血壓的合理性。

不過，這只是間接的推論。惡性高血壓與惡性腎硬化通常屬於高血壓急症，Metoprolol 並非這類情況的第一線用藥。0.9991 的高分僅代表模型計算結果，並沒有任何實際研究佐證。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

香港共有 35 張許可證，其中 32 張為有效的單一成分製劑，33 張為有效的複方製劑，2 張已註銷。以下列出 5 張主要許可證（本地資料未記載核准適應症文字與劑型）：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-19885 | BETALOC IV INJ IMG/ML | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-25678 | DENEX TAB 100MG | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |
| HK-30849 | BETALOC ZOK TAB 200MG | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-30850 | BETALOC ZOK TAB 100MG | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-34975 | BETALOC ZOK TAB 50MG CONTROL RELEASE | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 35 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 主要預測（惡性高血壓腎病）沒有任何臨床試驗或文獻，證據等級為 L5，僅有模型預測。
- Metoprolol 並非惡性高血壓或惡性腎硬化的第一線用藥，目前沒有足夠依據推進。

**若要推進需要：**
- 取得 DrugBank 的作用機轉資料，補足機轉分析
- 下載並解析香港衛生署仿單，確認警語與禁忌症
- 由腎臟科與心臟科專家評估其在惡性高血壓腎病的臨床角色
- 搜尋是否有直接針對此疾病的臨床或觀察性研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lopressor (metoprolol tartrate) prescribing information, Validus Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0283bc9d-6998-493a-824a-d4c85f704111) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lopressor (metoprolol tartrate) prescribing information, Validus Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0283bc9d-6998-493a-824a-d4c85f704111) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

