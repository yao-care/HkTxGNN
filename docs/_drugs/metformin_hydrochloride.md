---
layout: default
title: Metformin Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 666
evidence_level: L5
indication_count: 5
drugbank_id: DB00331
monitor_inn: "Metformin"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy"]
last_modified_at: 2026-12-22
description: "Metformin Hydrochloride：預測新適應症為典型僵人症候群 (classic stiff person syndrome)（證據等級 L5）。香港藥劑製品註冊：116 張（有效 114 張）"
---

# Metformin Hydrochloride
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Metformin Hydrochloride: 典型僵人症候群 (classic stiff person syndrome)
{: .text-alpha }

## 一句話總結

Metformin Hydrochloride 是一種雙胍類藥物，在香港已有多張許可證。
TxGNN 模型預測它可能對**典型僵人症候群 (classic stiff person syndrome)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 典型僵人症候群 (classic stiff person syndrome) |
| TxGNN 預測分數 | 0.9945 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 114 張／共 116 張） |
| 許可證數 | 116 張（有效 114 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Metformin Hydrochloride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Metformin 是一種抗高血糖藥物，可改善第 2 型糖尿病患者的葡萄糖耐受性，降低基礎及餐後血漿葡萄糖。Metformin 可減少肝臟葡萄糖生成、減少腸道對葡萄糖的吸收，並透過增加周邊組織對葡萄糖的攝取與利用而改善胰島素敏感性。」英文原文："Metformin is an antihyperglycemic agent which improves glucose tolerance in patients with type 2 diabetes mellitus, lowering both basal and postprandial plasma glucose. Metformin decreases hepatic glucose production, decreases intestinal absorption of glucose, and improves insulin sensitivity by increasing peripheral glucose uptake and utilization."（[DailyMed: Metformin Hydrochloride Extended Release (metformin hydrochloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14f3091c-f243-4364-b433-727c7d4ef8d5)，版本日期 2026-07-07；查閱日期 2026-12-22）。根據已知資訊，metformin 屬於雙胍類藥物，但本次整理的資料中沒有可用來評估其與僵人症候群之間關聯的機轉描述。

僵人症候群是一種自體免疫性神經疾病，與 GABA 能神經傳導及抗 GAD65 抗體病理有關。有人推測 metformin 的 AMPK 活化與免疫代謝調節作用可能與此相關，但這只是理論上的推測，沒有任何試驗或文獻佐證。

0.9945 的分數僅代表模型的計算結果，不能視為療效證據。另外，同為預測清單中的「局部僵硬肢體症候群 (focal stiff limb syndrome)」分數完全相同，顯示模型可能把這兩個相近疾病視為同一個訊號，而非各自獨立的證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

香港共有 116 張含 metformin 的許可證，其中單方 74 張有效、複方 40 張有效，另有 2 張已註銷。以下列出 5 張主要單方許可證。本地資料中這些許可證均未記載核准適應症文字。

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-02507 | MELBIN TAB 250MG | 單一成分 | MAIN LIFE CORP LTD | 有效 |
| HK-11385 | METFORMIN TAB 500MG (SYNCO) | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |
| HK-27087 | GLUCOPHAGE TAB 500MG | 單一成分 | MERCK PHARMACEUTICAL (HK) LIMITED | 有效 |
| HK-27705 | GLUCOPHAGE TAB 850MG | 單一成分 | MERCK PHARMACEUTICAL (HK) LIMITED | 有效 |
| HK-28748 | METFORMIN TAB 250MG (SYNCO) | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |

上表列出其中 5 張（共 116 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前僅有模型預測，沒有任何針對僵人症候群的臨床試驗或文獻，證據等級為 L5。
- 作用機轉資料缺漏，無法建立可信的機轉關聯，安全性資料也不完整。

**若要推進需要：**
- 補充 metformin 的作用機轉資料，並評估與僵人症候群病理（抗 GAD65、GABA 能功能異常）的關聯。
- 系統性檢索僵人症候群與 metformin 的臨床前研究、病例報告或觀察性研究。
- 取得香港原廠仿單的警語與禁忌資訊，進行安全性篩選。
- 若有初步證據，再評估神經內科專家意見及小型探索性試驗的可行性。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Metformin Hydrochloride Extended Release (metformin hydrochloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14f3091c-f243-4364-b433-727c7d4ef8d5) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Metformin Hydrochloride Extended Release (metformin hydrochloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14f3091c-f243-4364-b433-727c7d4ef8d5) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

