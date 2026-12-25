---
layout: default
title: Noradrenaline
parent: 僅模型預測 (L5)
nav_order: 741
evidence_level: L5
indication_count: 3
drugbank_id: DB00368
monitor_inn: "Norepinephrine"
predicted_indications: ["obstructive lung disease", "respiratory malformation", "Rienhoff syndrome"]
last_modified_at: 2026-12-22
description: "Noradrenaline：預測新適應症為阻塞性肺疾病 (obstructive lung disease)（證據等級 L5）。香港藥劑製品註冊：8 張（有效 8 張）"
---

# Noradrenaline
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

## Noradrenaline: 阻塞性肺疾病 (obstructive lung disease)
{: .text-alpha }

## 一句話總結

Noradrenaline（去甲腎上腺素）是一種內源性兒茶酚胺，作用於 α 與 β 腎上腺素受體，臨床上主要作為血管加壓劑使用。
TxGNN 模型預測它可能對**阻塞性肺疾病 (obstructive lung disease)** 有效，
但目前僅有 **1 個關聯性很低的臨床試驗**和多篇間接相關的文獻，沒有直接證據顯示它能治療此疾病。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 阻塞性肺疾病 (obstructive lung disease) |
| TxGNN 預測分數 | 0.9984 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 8 張／共 8 張） |
| 許可證數 | 8 張（有效 8 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Noradrenaline 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Norepinephrine 是一種周邊血管收縮劑（α腎上腺素作用），亦為心臟的正性肌力刺激劑及冠狀動脈擴張劑（β腎上腺素作用）。」英文原文："Norepinephrine is a peripheral vasoconstrictor (alpha-adrenergic action) and an inotropic stimulator of the heart and dilator of coronary arteries (beta-adrenergic action)."（[DailyMed: Norepinephrine Bitartrate In Dextrose (norepinephrine bitartrate) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=be3c6f4f-54fc-4cb3-a299-8a022515d396)，版本日期 2026-10-27；查閱日期 2026-12-22）。根據已知資訊，noradrenaline 是內源性兒茶酚胺，作用於 α 與 β 腎上腺素受體。刺激 β2 受體可引起支氣管擴張，且神經內分泌與壓力路徑會調節氣喘與慢性阻塞性肺病中的氣道發炎與血管張力，因此在生物學上有間接的關聯。

然而，noradrenaline 臨床上的主要作用是 α1 介導的血管收縮與升壓，並不作為支氣管擴張劑使用。選擇性 β2 受體作用劑已能涵蓋這個治療機轉，且效益與風險比更好。因此這個預測屬於合理但間接的假說，不應視為已有療效支持。

現有文獻多為敘述性回顧與會議摘要，主題圍繞壓力、神經內分泌調節與共病，並未直接證明 noradrenaline 能治療阻塞性肺疾病。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02966665](https://clinicaltrials.gov/study/NCT02966665) | Phase 1 | 招募中 | 420 | 血管功能、高血壓復健與運動的生理學研究；未以阻塞性肺疾病為研究對象，也未以 noradrenaline 作為介入，關聯性低 |

## 文獻證據

以下僅列出與主題較相關的文獻，皆非直接評估 noradrenaline 治療阻塞性肺疾病。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [37641216](https://pubmed.ncbi.nlm.nih.gov/37641216/) | 2023 | 世代研究 | Allergy Asthma Proc | 回溯性研究，探討血清素再吸收抑制劑與氣喘控制的關聯，並非 noradrenaline 本身 |
| [40870471](https://pubmed.ncbi.nlm.nih.gov/40870471/) | 2025 | Review | Medicina (Kaunas) | COPD 合併焦慮與憂鬱的盛行與處置 |
| [28539203](https://pubmed.ncbi.nlm.nih.gov/28539203/) | 2018 | Review | Allergol Int | 心理壓力、神經內分泌活性與過敏性氣喘惡化的交互作用 |
| [24486056](https://pubmed.ncbi.nlm.nih.gov/24486056/) | 2014 | Review | Semin Immunol | 交感神經系統與免疫系統對發炎的神經內分泌調節 |
| [2003685](https://pubmed.ncbi.nlm.nih.gov/2003685/) | 1991 | Review | Am Rev Respir Dis | 氣道血管與水腫的神經控制，交感神經釋放 norepinephrine 與 NPY 造成血管收縮 |
| [10951892](https://pubmed.ncbi.nlm.nih.gov/10951892/) | 2000 | Review | Allergy Asthma Proc | 壓力、免疫調節與氣喘的關係 |
| [3332227](https://pubmed.ncbi.nlm.nih.gov/3332227/) | 1987 | Review | Crit Care Clin | 重症照護中的兒茶酚胺 |
| [29030339](https://pubmed.ncbi.nlm.nih.gov/29030339/) | 2018 | 生理學研究 | Am J Physiol Heart Circ Physiol | 探討 COPD 患者運動時肌肉 α 腎上腺素反應性與 ATP 誘發的血管擴張 |
| [21271508](https://pubmed.ncbi.nlm.nih.gov/21271508/) | 2011 | 回顧 | Pneumologie | 氣喘與 COPD 的氣道神經支配 |
| [29696025](https://pubmed.ncbi.nlm.nih.gov/29696025/) | 2018 | 回顧 | Front Immunol | 過敏性氣喘與病毒感染交界處的腎上腺素訊號 |

## 香港上市資訊

目前香港有 8 張單一成分的有效許可證，皆為輸注用濃縮溶液。

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-43632 | LEVOPHED INJ 4MG (BASE)/4ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-62831 | NORADRENALINE AGUETTANT CONCENTRATE FOR SOLUTION FOR INFUSION 1MG/ML | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-63259 | NEPIVELL CONCENTRATE FOR SOLUTION FOR INFUSION 1MG/ML | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |
| HK-64209 | NORADRENALINE SINTETICA CONCENTRATE FOR SOLUTION FOR INFUSION 4MG/4ML | 單一成分 | MEKIM LTD | 有效 |
| HK-65386 | LEVOPHED SF CONCENTRATE FOR SOLUTION FOR INFUSION1MG/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 8 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-noradrenaline-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Noradrenaline 在資料中有 8 項註冊，其中 8 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | noradrenaline (as bitartrate) | 8 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 2 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 1 |
| 註冊證持有商 | MEKIM LTD | 1 |
| 註冊證持有商 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 1 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 1 |
| 註冊證持有商 | 其餘 2 項 | 2 |
| 製劑類別 | 單一成分 | 8 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 8 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-noradrenaline-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何研究直接評估 noradrenaline 對阻塞性肺疾病的療效，僅有模型預測與間接的生理學、神經內分泌文獻，因此證據等級為 L5。
- 其主要藥理作用是血管收縮與升壓，並非支氣管擴張，且已有更適合的 β2 選擇性藥物，預期效益與風險比不佳。

**若要推進需要：**
- 補齊作用機轉資料與香港仿單的警語、禁忌資料
- 以文獻與機轉研究釐清 noradrenaline 在氣道的實際作用，並與現有 β2 作用劑比較是否有任何增益
- 取得至少一項直接以阻塞性肺疾病為研究對象的臨床或前臨床證據，再重新評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Norepinephrine Bitartrate In Dextrose (norepinephrine bitartrate) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=be3c6f4f-54fc-4cb3-a299-8a022515d396) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Norepinephrine Bitartrate In Dextrose (norepinephrine bitartrate) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=be3c6f4f-54fc-4cb3-a299-8a022515d396) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 8 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

