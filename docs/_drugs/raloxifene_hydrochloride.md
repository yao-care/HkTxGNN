---
layout: default
title: Raloxifene Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 897
evidence_level: L5
indication_count: 4
drugbank_id: DB00481
monitor_inn: "Raloxifene"
predicted_indications: ["duodenal ulcer (disease)", "hypoalphalipoproteinemia", "duodenal obstruction", "duodenogastric reflux"]
last_modified_at: 2026-12-22
description: "Raloxifene Hydrochloride：預測新適應症為Duodenal ulcer (disease)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Raloxifene Hydrochloride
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

## Raloxifene Hydrochloride: Duodenal ulcer (disease)
{: .text-alpha }

## 一句話總結

Raloxifene hydrochloride 是一種選擇性雌激素受體調節劑（SERM），目前在香港有 3 張有效的單一成分許可證。
TxGNN 模型預測它可能對**十二指腸潰瘍 (duodenal ulcer)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Duodenal ulcer (disease) |
| TxGNN 預測分數 | 0.9972 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Raloxifene Hydrochloride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Raloxifene 為一種雌激素促效劑／拮抗劑，通常稱為選擇性雌激素受體調節劑（SERM）。Raloxifene 的生物作用主要經由與雌激素受體結合而介導。此結合可在某些組織中活化雌激素路徑（促效作用），而在其他組織中阻斷雌激素路徑（拮抗作用）。」英文原文："Raloxifene is an estrogen agonist/antagonist, commonly referred to as a selective estrogen receptor modulator (SERM). The biological actions of raloxifene are largely mediated through binding to estrogen receptors. This binding results in activation of estrogenic pathways in some tissues (agonism) and blockade of estrogenic pathways in others (antagonism)."（[DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9)，版本日期 2026-02-11；查閱日期 2026-12-22）。已知 raloxifene 是選擇性雌激素受體調節劑，作用於骨骼、乳房與子宮組織的雌激素受體。

就十二指腸潰瘍的病理生理（幽門螺旋桿菌感染、胃酸過度分泌、黏膜防禦機制）而言，目前沒有已知的路徑能與 raloxifene 的藥理作用連結。0.9972 的分數僅為模型預測結果，沒有任何臨床試驗或文獻佐證，機轉上的合理性不足。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-44728 | EVISTA TAB 60MG | 單一成分 | LOTUS PHARMACEUTICAL HK LIMITED | 有效 |
| HK-60424 | APO-RALOXIFENE TAB 60MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-65669 | RALOXIFENE STADA TABLETS 60MG | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
本預測僅來自模型分數，沒有任何臨床試驗或文獻直接研究十二指腸潰瘍，證據等級為 L5。此外，raloxifene 的作用機轉與十二指腸潰瘍的病理之間沒有已知的關聯，不建議推進。

**若要推進需要：**
- 取得 raloxifene 的作用機轉資料，並檢視是否存在與十二指腸潰瘍相關的生物學路徑
- 以文獻回顧或前臨床研究，確認是否有任何直接證據支持此適應症
- 取得香港衛生署核准的仿單，確認警語、禁忌症與藥物交互作用
- 若上述工作未發現支持證據，建議不再投入資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

