---
layout: default
title: Amiodarone Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 61
evidence_level: L5
indication_count: 9
drugbank_id: DB01118
monitor_inn: "Amiodarone"
predicted_indications: ["catecholaminergic polymorphic ventricular tachycardia", "incessant infant ventricular tachycardia", "obsolete bundle branch block", "rheumatoid arthritis", "brachydactyly-syndactyly syndrome", "heparin cofactor 2 deficiency", "trichotillomania", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "gout"]
last_modified_at: 2026-12-22
description: "Amiodarone Hydrochloride：預測新適應症為兒茶酚胺敏感性多形性心室頻脈 (catecholaminergic polymorphic ventricular tachycardia)（證據等級 L5）。香港藥劑製品註冊：7 張（有效 7 張）"
---

# Amiodarone Hydrochloride
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Amiodarone Hydrochloride: 兒茶酚胺敏感性多形性心室頻脈 (catecholaminergic polymorphic ventricular tachycardia)
{: .text-alpha }

## 一句話總結

Amiodarone Hydrochloride 是一種抗心律不整藥物，在香港已有多張單一成分許可證。
TxGNN 模型預測它可能對**兒茶酚胺敏感性多形性心室頻脈 (catecholaminergic polymorphic ventricular tachycardia)** 有效，
目前**沒有登記的臨床試驗**，僅有 **10 篇文獻**，且多為病例報告與回顧，並無直接評估 amiodarone 療效的對照研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 兒茶酚胺敏感性多形性心室頻脈 (catecholaminergic polymorphic ventricular tachycardia) |
| TxGNN 預測分數 | 0.9978 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 7 張／共 7 張） |
| 許可證數 | 7 張（有效 7 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Amiodarone Hydrochloride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Amiodarone 被視為第 III 類抗心律不整藥物，但具有 Vaughan Williams 分類全部四類的電生理特性。與第 I 類藥物相同，amiodarone 在快速節律頻率下會阻斷鈉離子通道；與第 II 類藥物相同，amiodarone 具有非競爭性的抗交感神經作用。」英文原文："Amiodarone is considered a class III antiarrhythmic drug, but it possesses electrophysiologic characteristics of all four Vaughan Williams classes. Like class I drugs, amiodarone blocks sodium channels at rapid pacing frequencies, and like class II drugs, amiodarone exerts a noncompetitive antisympathetic action."（[DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3)，版本日期 2025-11-05；查閱日期 2026-12-22）。就一般藥理認知，amiodarone 可阻斷鉀、鈉、鈣離子通道，並具有 β 腎上腺素拮抗作用。這些作用理論上可能抑制由交感神經刺激誘發的心室心律不整。

CPVT 是一種罕見的遺傳性心律疾病，與 RYR2 介導的鈣離子釋放異常有關，在運動或情緒壓力下誘發心室頻脈。從機轉上看，amiodarone 的多通道與 β 阻斷作用有可能適用。

不過，CPVT 的既有治療為 β 阻斷劑與 flecainide。文獻中 amiodarone 主要是難治型或風暴型病例的救援或輔助用藥，因此這個預測目前僅屬於研究假說層級。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [26513538](https://pubmed.ncbi.nlm.nih.gov/26513538/) | 2015 | Review | Expert Opin Pharmacother | 回顧心室心律不整的藥物治療進展，抗心律不整藥在急性轉復與長期預防仍具重要性 |
| [35892906](https://pubmed.ncbi.nlm.nih.gov/35892906/) | 2022 | Cohort（系統性回顧） | Life (Basel) | 探討中國 CPVT 患者的臨床特徵、基因與心律不整結果 |
| [39076628](https://pubmed.ncbi.nlm.nih.gov/39076628/) | 2022 | Cohort | Rev Cardiovasc Med | 回溯性分析中國城市 CPVT 患者的臨床、基因、醫療資源使用與費用 |
| [22553997](https://pubmed.ncbi.nlm.nih.gov/22553997/) | 2012 | Case report | Pacing Clin Electrophysiol | Flecainide 抑制 CPVT 患者去顫器誘發的風暴 |
| [39735866](https://pubmed.ncbi.nlm.nih.gov/39735866/) | 2024 | Case report | Front Cardiovasc Med | 青少年 CPVT 在左側後再行右側心臟交感神經切除，成功控制 |
| [29668588](https://pubmed.ncbi.nlm.nih.gov/29668588/) | 2018 | Case report | Medicine | 9 歲兒童 RYR2 突變 CPVT 延遲 6 年才確診 |
| [30116135](https://pubmed.ncbi.nlm.nih.gov/30116135/) | 2018 | Case report | Turk Pediatri Arsivi | 2 歲幼兒以心臟驟停表現的 CPVT |
| [37852665](https://pubmed.ncbi.nlm.nih.gov/37852665/) | 2023 | Case report | BMJ Case Rep | 幼童院外心臟驟停，反覆室性頻脈／心室顫動，需偏離標準復甦流程 |
| [22218697](https://pubmed.ncbi.nlm.nih.gov/22218697/) | 2012 | Case report | Anesth Analg | 長 QT 症候群新生兒的難治性心室心律不整，使用 lidocaine、esmolol 與 amiodarone 等多重藥物 |
| [43117316](https://pubmed.ncbi.nlm.nih.gov/43117316/) | 2026 | Case report | JACC Case Rep | CPVT 合併早期收縮誘發心肌病變與血管迷走神經性暈厥 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-27294 | CORDARONE TAB 200MG | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-27296 | CORDARONE INJECTABLE SOLUTION 0.15G/3ML | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-58487 | ADARONE TAB 200MG | 單一成分 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 有效 |
| HK-60895 | AMIODARONE SANDOZ TAB 200MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-65597 | AMIODARONE GP TABLETS 200MG | 單一成分 | CNW (HK) LTD | 有效 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

香港已有 7 張有效的單一成分許可證（均為現行有效），涵蓋注射劑與 200 mg 錠劑。許可證明細由程式另行產生。

## 細胞毒性

本藥為抗心律不整藥物，非抗腫瘤藥物，不適用此章節。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
沒有任何登記的臨床試驗，文獻中也沒有直接研究 amiodarone 用於 CPVT 的研究，僅有回顧與病例報告，證據等級為 L5。既有標準治療（β 阻斷劑、flecainide）已相對明確，amiodarone 目前只是難治病例的救援選項。

**若要推進需要：**
- 取得 amiodarone 用於 CPVT 的直接臨床資料（如病例系列或對照研究）
- 補充作用機轉資料，並釐清與 β 阻斷劑、flecainide 的相對定位
- 取得香港仿單的警語與禁忌，進行安全性評估（長期使用的甲狀腺、肝臟、肺部毒性與致心律不整風險）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

