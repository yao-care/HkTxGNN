---
layout: default
title: Donepezil Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 350
evidence_level: L5
indication_count: 8
drugbank_id: DB00843
monitor_inn: "Donepezil"
predicted_indications: ["psychogenic movement disorders", "chronic tic disorder", "primary orthostatic tremor", "benign shuddering attacks", "extrapyramidal and movement disease", "tremor-nystagmus-duodenal ulcer syndrome", "benign paroxysmal tonic upgaze of childhood with ataxia", "lingual-facial-buccal dyskinesia"]
last_modified_at: 2026-12-22
description: "Donepezil Hydrochloride：預測新適應症為心因性動作障礙 (psychogenic movement disorders)（證據等級 L5）。香港藥劑製品註冊：31 張（有效 31 張）"
---

# Donepezil Hydrochloride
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

## Donepezil Hydrochloride: 心因性動作障礙 (psychogenic movement disorders)
{: .text-alpha }

## 一句話總結

Donepezil Hydrochloride 是一種乙醯膽鹼酯酶抑制劑，在香港已有多張單方許可證。
TxGNN 模型預測它可能對**心因性動作障礙 (psychogenic movement disorders)** 有效，
但目前**沒有臨床試驗**，僅有 **2 篇個案報告**，且內容皆為 donepezil 引起動作異常的不良反應，並非治療證據。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 心因性動作障礙 (psychogenic movement disorders) |
| TxGNN 預測分數 | 0.9923 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 31 張／共 31 張） |
| 許可證數 | 31 張（有效 31 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Donepezil Hydrochloride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「目前有關阿茲海默症認知體徵及症狀發病機制的理論，將其中部分體徵及症狀歸因於膽鹼能神經傳遞不足。Donepezil hydrochloride被推測是透過增強膽鹼能功能而發揮其治療作用。」英文原文："Current theories on the pathogenesis of the cognitive signs and symptoms of Alzheimer's disease attribute some of them to a deficiency of cholinergic neurotransmission. Donepezil hydrochloride is postulated to exert its therapeutic effect by enhancing cholinergic function."（[DailyMed: donepezil hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41c095b6-acd9-4627-a813-bbca7ecafee5)，版本日期 2026-11-19；查閱日期 2026-12-22）。Donepezil 屬於乙醯膽鹼酯酶抑制劑，一般認為其作用是提高腦內膽鹼性傳導，但本報告所整理的資料未提供進一步機轉細節。

就現有資料而言，這項預測**缺乏可信的治療關聯**。取得的兩篇文獻皆為個案報告，描述的是 donepezil **誘發**動作異常（Pisa 症候群、頸部肌張力不全），屬於不良反應訊號，而非治療證據。膽鹼性過度活化可能是這些肌張力不全反應的原因，這反而不支持藥物有益。

因此，較高的 TxGNN 分數（0.9923）較可能反映模型網路上與動作障礙相關節點的鄰近性，並未獲得臨床文獻支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [28104598](https://pubmed.ncbi.nlm.nih.gov/28104598/) | 2017 | 個案報告 | Age and Ageing | Donepezil 引起 Pisa 症候群，可能與併用藥物的藥動學交互作用有關；停藥後改善 |
| [20235482](https://pubmed.ncbi.nlm.nih.gov/20235482/) | 2010 | 個案報告 | Rinsho Shinkeigaku | 路易氏體失智症患者服用 donepezil 後出現頸部肌張力不全，停藥後緩解 |

兩篇文獻皆為不良反應報告，不能視為支持此預測的證據。

## 香港上市資訊

香港共有 31 張有效的單方許可證，以下列出 5 張主要許可證：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-42885 | ARICEPT TAB 5MG | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |
| HK-42889 | ARICEPT TAB 10MG | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |
| HK-58711 | ARICEPT EVESS ORODISPERSIBLE TAB 10MG | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |
| HK-58712 | ARICEPT EVESS ORODISPERSIBLE TAB 5MG | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |
| HK-59867 | ALZEDON TAB 5MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 31 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

另外，本次取得的文獻顯示，donepezil 與 Pisa 症候群、頸部肌張力不全等動作異常的不良反應有關，若考慮用於動作障礙族群，須特別留意此風險。

## 結論與下一步

**決策：Hold**

**理由：**
- 僅有模型預測，無臨床試驗，且僅有的兩篇文獻為 donepezil 引起動作異常的個案報告，屬於風險訊號而非療效證據。
- 機轉資料缺失，也沒有可信的治療關聯可支持此預測。

**若要推進需要：**
- 補充 donepezil 的作用機轉資料
- 取得香港仿單的警語與禁忌資料，完成安全性篩選
- 找到直接針對心因性動作障礙的臨床或機轉研究，目前無此類證據
- 評估 donepezil 誘發動作異常的風險，是否與此預測方向相互抵觸

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: donepezil hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41c095b6-acd9-4627-a813-bbca7ecafee5) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

