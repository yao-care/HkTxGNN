---
layout: default
title: Labetalol Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 587
evidence_level: L5
indication_count: 3
drugbank_id: DB00598
monitor_inn: "Labetalol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism"]
last_modified_at: 2026-12-22
description: "Labetalol Hydrochloride：預測新適應症為惡性高血壓腎病變 (malignant hypertensive renal disease)（證據等級 L5）。香港藥劑製品註冊：7 張（有效 7 張）"
---

# Labetalol Hydrochloride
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

## Labetalol Hydrochloride: 惡性高血壓腎病變 (malignant hypertensive renal disease)
{: .text-alpha }

## 一句話總結

Labetalol Hydrochloride 是兼具 α1 與非選擇性 β 腎上腺素受體阻斷作用的降血壓藥物。
TxGNN 模型預測它可能對**惡性高血壓腎病變 (malignant hypertensive renal disease)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 惡性高血壓腎病變 (malignant hypertensive renal disease) |
| TxGNN 預測分數 | 0.9908 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 7 張／共 7 張） |
| 許可證數 | 7 張（有效 7 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Labetalol Hydrochloride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Labetalol hydrochloride兼具選擇性、競爭性的alpha1‑腎上腺素能阻斷活性，以及非選擇性、競爭性的beta‑腎上腺素能阻斷活性。口服及靜脈注射（IV）給藥後，alpha與beta‑阻斷作用的比率估計分別約為1:3及1:7。」英文原文："Labetalol hydrochloride combines both selective, competitive, alpha1‑adrenergic blocking and nonselective, competitive, beta‑adrenergic blocking activity. The ratios of alpha- to beta‑blockade have been estimated to be approximately 1:3 and 1:7 following oral and intravenous (IV) administration, respectively."（[DailyMed: labetalol hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2e50571-d8c1-43e7-b90f-877ba1c35c9b)，版本日期 2026-08-31；查閱日期 2026-12-22）。根據已知資訊，labetalol 同時阻斷 α1 與 β 腎上腺素受體，透過降低周邊血管阻力與心輸出量來降低血壓。靜脈注射劑型在臨床上常用於嚴重高血壓。

惡性高血壓腎病變是嚴重高血壓造成的腎臟損傷，核心問題是血壓急劇且持續升高。從機轉上看，能快速、有效降壓的藥物在理論上可能有幫助，這也是模型給出高分的可能原因。

不過，這只是生物學上的推論。本次整理的資料中沒有針對此疾病的試驗或文獻，無法驗證機轉連結，分數本身也不代表療效證據。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-02800 | TRANDATE TAB 200MG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-02802 | TRANDATE TAB 100MG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-54798 | APT-LABETALOL TAB 200MG | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-54799 | APT-LABETALOL TAB 100MG | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-57922 | TRANDATE INJ 5MG/ML (TAIWAN) | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

目前共有 7 張許可證，以上列出 5 張主要許可證，皆為有效的單一成分製劑。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前只有模型預測，沒有針對惡性高血壓腎病變的臨床試驗或文獻，證據等級為 L5。
- 作用機轉與原廠安全性資料也尚未取得，無法進一步評估風險與效益。

**若要推進需要：**
- 取得 labetalol 的作用機轉資料（例如查詢 DrugBank）
- 下載並解析香港衛生署的仿單，確認警語、禁忌與核准適應症
- 系統性搜尋 labetalol 用於惡性高血壓及高血壓腎損傷的臨床研究與文獻
- 若有初步證據，再評估腎功能受損族群的劑量與安全性監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: labetalol hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2e50571-d8c1-43e7-b90f-877ba1c35c9b) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

