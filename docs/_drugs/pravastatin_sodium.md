---
layout: default
title: Pravastatin Sodium
parent: 僅模型預測 (L5)
nav_order: 862
evidence_level: L5
indication_count: 6
drugbank_id: DB00175
monitor_inn: "Pravastatin"
predicted_indications: ["HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "hypoalphalipoproteinemia", "cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-22
description: "Pravastatin Sodium：預測新適應症為愛滋病毒感染 (HIV infectious disease)（證據等級 L5）。香港藥劑製品註冊：8 張（有效 6 張）"
---

# Pravastatin Sodium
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

## Pravastatin Sodium: 愛滋病毒感染 (HIV infectious disease)
{: .text-alpha }

## 一句話總結

Pravastatin Sodium 是 statin 類降血脂藥物，在香港已有多張有效許可證。
TxGNN 模型預測它可能與**愛滋病毒感染 (HIV infectious disease)** 相關，預測分數為 0.9974。
目前有 **13 個臨床試驗**和 **20 篇文獻**與這個方向有關，但它們多半探討的是 HIV 患者的血脂異常處理，並非評估藥物對病毒感染本身的療效。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 愛滋病毒感染 (HIV infectious disease) |
| TxGNN 預測分數 | 0.9974 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 8 張） |
| 許可證數 | 8 張（有效 6 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Pravastatin Sodium 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Pravastatin 是 HMG-CoA 還原酶的可逆性抑制劑，此酶為將 HMG-CoA 轉化為 mevalonate（膽固醇的前驅物）的速率限制酶。」英文原文："Pravastatin is a reversible inhibitor of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol."（[DailyMed: pravastatin sodium prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6ca01de3-a0f9-4cfb-b36a-723c7c42e2a4)，版本日期 2026-12-03；查閱日期 2026-12-22）。Pravastatin 屬於 statin 類，一般認為透過抑制 HMG-CoA 還原酶來降低膽固醇，但本次整理的資料並未提供針對 HIV 的機轉證據。

現有研究顯示，HIV 患者常因感染本身或抗病毒治療（特別是蛋白酶抑制劑）而出現血脂異常，心血管風險也較高。因此多項研究把 pravastatin 用在 HIV 患者身上，評估它降血脂和降低心血管風險的效果。

這些研究支持的是「HIV 患者的血脂與心血管管理」，並沒有顯示 pravastatin 能抑制病毒或治療 HIV 感染本身。TxGNN 的高分預測反映的可能是兩者在研究資料中常同時出現，不能直接解讀為抗病毒療效。

## 臨床試驗證據

以下試驗的研究對象多為 HIV 感染者，探討的是血脂或藥物交互作用，並非 HIV 感染本身的療效。

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00006412](https://clinicaltrials.gov/study/NCT00006412) | Phase 3 | 完成 | 630 | 比較 fenofibrate 與 pravastatin 用於 HIV 感染者血脂異常的安全性與效果 |
| [NCT00227500](https://clinicaltrials.gov/study/NCT00227500) | Phase 4 | 完成 | 40 | 雙盲安慰劑對照，評估 pravastatin 對使用蛋白酶抑制劑的 HIV 患者高血脂的效果 |
| [NCT00221754](https://clinicaltrials.gov/study/NCT00221754) | Phase 2 | 完成 | 21 | 雙盲試驗，評估 pravastatin 用於使用蛋白酶抑制劑、高膽固醇的 HIV 患者 |
| [NCT00117494](https://clinicaltrials.gov/study/NCT00117494) | Phase 4 | 完成 | 86 | 比較 rosuvastatin 與 pravastatin 用於接受抗反轉錄病毒藥物治療的血脂異常患者 |
| [NCT00843661](https://clinicaltrials.gov/study/NCT00843661) | Phase 4 | 未知 | 60 | 比較 ezetimibe 加 fenofibrate 與 pravastatin 單用，對象為使用蛋白酶抑制劑的 HIV 患者 |
| [NCT02841774](https://clinicaltrials.gov/study/NCT02841774) | Phase 2 | 完成 | 10 | 比較 pravastatin 與高劑量 rosuvastatin，對象為合併冠心病的 HIV 感染者 |
| [NCT00982189](https://clinicaltrials.gov/study/NCT00982189) | 不適用 | 完成 | 37 | 低劑量複方藥丸（polypill）用於降低 HIV 感染者的心血管風險的先導研究 |
| [NCT00630734](https://clinicaltrials.gov/study/NCT00630734) | Phase 4 | 完成 | 32 | 探討 darunavir/ritonavir 與 pravastatin 交互作用的個體差異及 SLCO1B1 基因多型性的角色 |
| [NCT00665717](https://clinicaltrials.gov/study/NCT00665717) | Phase 1 | 完成 | 24 | 健康受試者中 raltegravir 與 pravastatin 的藥物動力學交互作用 |
| [NCT00000941](https://clinicaltrials.gov/study/NCT00000941) | Phase 1 | 完成 | 56 | 蛋白酶抑制劑與降血脂藥（含 pravastatin）之間的藥物動力學交互作用 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [28416195](https://pubmed.ncbi.nlm.nih.gov/28416195/) | 2017 | RCT | The Lancet HIV | INTREPID：比較 pitavastatin 與 pravastatin 用於 HIV-1 感染且血脂異常的成人，兩者皆不依賴 CYP450 代謝 |
| [16603852](https://pubmed.ncbi.nlm.nih.gov/16603852/) | 2006 | RCT | AIDS | 隨機安慰劑對照，評估 pravastatin 對使用蛋白酶抑制劑、高膽固醇男性 HIV 患者的體組成與心血管風險標記的影響 |
| [18991624](https://pubmed.ncbi.nlm.nih.gov/18991624/) | 2008 | 隨機開放性研究 | Current HIV Research | 比較 rosuvastatin、pravastatin、atorvastatin 用於使用蛋白酶抑制劑的 HIV 患者高膽固醇血症 |
| [28011249](https://pubmed.ncbi.nlm.nih.gov/28011249/) | 2017 | 臨床研究 | Comptes Rendus Biologies | 評估 rosuvastatin 或 pravastatin 治療 45 天對 HDL 亞型分布的影響 |
| [25907504](https://pubmed.ncbi.nlm.nih.gov/25907504/) | 2015 | 系統性回顧 | The American Journal of Cardiology | 回顧 statin 在 HIV 感染者中的用途，指出此族群心血管風險較高 |
| [23703578](https://pubmed.ncbi.nlm.nih.gov/23703578/) | 2013 | Review | Clinical Pharmacokinetics | 整理 statin 與抗病毒蛋白酶抑制劑的藥物交互作用 |
| [32240298](https://pubmed.ncbi.nlm.nih.gov/32240298/) | 2020 | Review | Journal of Antimicrobial Chemotherapy | 實務上處理抗反轉錄病毒藥物與 statin 的交互作用 |
| [28364370](https://pubmed.ncbi.nlm.nih.gov/28364370/) | 2017 | Review | American Journal of Cardiovascular Drugs | 處理 statin 與 HIV 藥物交互作用的建議 |
| [27192322](https://pubmed.ncbi.nlm.nih.gov/27192322/) | 2016 | Review | Expert Opinion on Pharmacotherapy | 整理 HIV 相關代謝異常的藥物治療 |
| [30174281](https://pubmed.ncbi.nlm.nih.gov/30174281/) | 2018 | RCT 衍生分析 | EBioMedicine | 以蛋白質體學分析 INTREPID 試驗中 statin 對 HIV 患者心血管相關路徑的影響 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-49921 | APO-PRAVASTATIN TAB 20MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-52735 | APO-PRAVASTATIN TAB 10MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-52753 | PMS-PRAVASTATIN TAB 10MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-52754 | PMS-PRAVASTATIN TAB 20MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-52755 | PMS-PRAVASTATIN TAB 40MG | 單一成分 | TRENTON-BOMA LTD | 有效 |

上表列出其中 5 張（共 8 張）。

<!-- licenses:end -->

目前在香港為已上市狀態，持有多張有效許可證，包含單一成分製劑與複方製劑。複方製劑的許可證不能用來說明單一成分 pravastatin 的核准或上市情形。

## 安全性考量

安全性資訊請參考原廠仿單。

另外，文獻與臨床試驗顯示，statin 與 HIV 蛋白酶抑制劑等抗病毒藥物可能有藥物交互作用，若用於 HIV 患者，需特別評估併用藥物。

## 結論與下一步

**決策：Hold**

**理由：**
- 現有試驗與文獻研究的是 HIV 感染者的血脂異常和心血管風險管理，沒有研究直接證明 pravastatin 能治療 HIV 感染本身，因此證據等級只能判定為 L5。
- 高預測分數不等於抗病毒療效，不宜據此推進新適應症。

**若要推進需要：**
- 先釐清目標：是要探討抗病毒或免疫調節作用，還是只做 HIV 患者的血脂與心血管管理。
- 補充 pravastatin 的作用機轉資料，並檢視其與 HIV 病程相關的機轉證據。
- 若要評估抗病毒作用，需要有直接以病毒學或免疫學指標為終點的臨床研究。
- 取得香港原廠仿單，完成警語、禁忌與藥物交互作用的安全性審查。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: pravastatin sodium prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6ca01de3-a0f9-4cfb-b36a-723c7c42e2a4) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: pravastatin sodium prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6ca01de3-a0f9-4cfb-b36a-723c7c42e2a4) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

