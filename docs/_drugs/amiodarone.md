---
layout: default
title: Amiodarone
parent: 僅模型預測 (L5)
nav_order: 54
drugbank_id: DB01118
evidence_level: L5
indication_count: 9
monitor_inn: "Amiodarone"
predicted_indications: ["catecholaminergic polymorphic ventricular tachycardia", "incessant infant ventricular tachycardia", "obsolete bundle branch block", "rheumatoid arthritis", "brachydactyly-syndactyly syndrome", "heparin cofactor 2 deficiency", "trichotillomania", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "gout"]
last_modified_at: 2026-11-24
description: "Amiodarone：預測新適應症為兒茶酚胺敏感性多形性心室頻脈 (catecholaminergic polymorphic ventricular tachycardia)（證據等級 L5）。香港藥劑製品註冊：7 張（有效 7 張）"
---

# Amiodarone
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

## Amiodarone: 兒茶酚胺敏感性多形性心室頻脈 (catecholaminergic polymorphic ventricular tachycardia)
{: .text-alpha }

## 一句話總結

Amiodarone 是一種多通道抗心律不整藥，作用於鉀、鈉、鈣通道並具有 β 腎上腺素阻斷作用。
TxGNN 模型預測它可能對**兒茶酚胺敏感性多形性心室頻脈 (catecholaminergic polymorphic ventricular tachycardia)** 有效，
但目前**沒有臨床試驗**，也沒有任何研究直接以 amiodarone 治療此疾病，證據等級為 L5（僅有模型預測）。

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

Amiodarone 屬於多通道抗心律不整藥，可阻斷鉀、鈉、鈣通道及 β 腎上腺素受體。理論上，這些作用可能抑制由兒茶酚胺誘發的心室性心律不整。根據美國 FDA 核准的 Amiodarone 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Amiodarone 被視為第 III 類抗心律不整藥物，但具有 Vaughan Williams 分類全部四類的電生理特性。與第 I 類藥物相同，amiodarone 在快速節律頻率下會阻斷鈉離子通道；與第 II 類藥物相同，amiodarone 具有非競爭性的抗交感神經作用。」英文原文："Amiodarone is considered a class III antiarrhythmic drug, but it possesses electrophysiologic characteristics of all four Vaughan Williams classes. Like class I drugs, amiodarone blocks sodium channels at rapid pacing frequencies, and like class II drugs, amiodarone exerts a noncompetitive antisympathetic action."（[DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3)，版本日期 2025-11-05；查閱日期 2026-11-19）。

不過，此疾病的核心機制是 RYR2 或 CASQ2 基因異常導致的舒張期鈣離子滲漏。目前已確立的治療為 β 阻斷劑與 flecainide，amiodarone 在此疾病中一般被認為效果不佳或不如前者。因此，高預測分數並不代表有實際療效。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列文獻都在描述此疾病本身、其他治療方式或相關背景，沒有一篇以 amiodarone 作為主要治療進行評估。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [35892906](https://pubmed.ncbi.nlm.nih.gov/35892906/) | 2022 | 系統性回顧 | Life (Basel) | 彙整中國 CPVT 患者的臨床特徵、基因發現與心律不整結果 |
| [39076628](https://pubmed.ncbi.nlm.nih.gov/39076628/) | 2022 | 世代研究 | Reviews in Cardiovascular Medicine | 描述 CPVT 患者的臨床特徵、基因基礎、醫療資源使用與費用 |
| [26513538](https://pubmed.ncbi.nlm.nih.gov/26513538/) | 2015 | 回顧 | Expert Opinion on Pharmacotherapy | 室性心律不整藥物治療進展 |
| [22553997](https://pubmed.ncbi.nlm.nih.gov/22553997/) | 2012 | 病例報告 | PACE | Flecainide 抑制 CPVT 患者的去顫器誘發風暴 |
| [39735866](https://pubmed.ncbi.nlm.nih.gov/39735866/) | 2024 | 病例報告 | Front Cardiovasc Med | 青少年 CPVT 經右側心臟交感神經切除後獲得緩解 |
| [29668588](https://pubmed.ncbi.nlm.nih.gov/29668588/) | 2018 | 病例報告 | Medicine | 兒童 RYR2 突變 CPVT 延遲診斷 6 年 |
| [30116135](https://pubmed.ncbi.nlm.nih.gov/30116135/) | 2018 | 病例報告 | Turk Pediatri Arsivi | 以心臟驟停表現的幼童 CPVT |
| [37852665](https://pubmed.ncbi.nlm.nih.gov/37852665/) | 2023 | 病例報告 | BMJ Case Reports | 幼童心臟驟停的診斷困境與復甦處置 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-27296 | CORDARONE INJECTABLE SOLUTION 0.15G/3ML | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-66829 | AMIODARONE RIVOPHARM TABLETS 200MG | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |
| HK-27294 | CORDARONE TAB 200MG | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-65597 | AMIODARONE GP TABLETS 200MG | 單一成分 | CNW (HK) LTD | 有效 |
| HK-60895 | AMIODARONE SANDOZ TAB 200MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-amiodarone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Amiodarone 在資料中有 7 項註冊，其中 7 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | amiodarone hydrochloride | 7 |
| 註冊證持有商 | SANOFI HONG KONG LIMITED | 2 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 1 |
| 註冊證持有商 | CNW (HK) LTD | 1 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 1 |
| 註冊證持有商 | MEKIM LTD | 1 |
| 註冊證持有商 | 其餘 1 項 | 1 |
| 製劑類別 | 單一成分 | 7 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 7 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-amiodarone-1 -->

## 安全性考量

- **藥物交互作用**：本報告彙整的資料顯示共 100 筆交互作用記錄，部分為嚴重等級，例如 cisapride、clarithromycin、dolasetron、eliglustat、amphotericin B 類、hydrocortisone、dexamethasone、clotrimazole 與 agalsidase beta。其中數項與 QT 延長或電解質異常風險相關，合併使用須謹慎。
- **需特別留意的病況**：資料庫記錄與 amiodarone 有禁忌關聯的病況包括長 QT 症候群、房室傳導阻滯、病竇症候群、肝臟疾病、甲狀腺功能低下或亢進、間質性肺病、視神經病變及周邊神經病變等。此為資料庫關聯，並非仿單原文。

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或研究直接評估 amiodarone 治療此疾病，證據僅為模型預測（L5）。
- 此疾病已有 β 阻斷劑與 flecainide 等確立療法，amiodarone 一般被認為效果不佳，且其甲狀腺、肺部、肝臟與 QT 相關安全性風險不可忽視。

**若要推進需要：**
- 直接比較 amiodarone 與標準療法於此疾病的臨床或前臨床研究
- 詳細的作用機轉資料，以及其對 RYR2/CASQ2 相關鈣離子滲漏的影響
- 香港仿單的警語與禁忌症資料，以及針對此族群的安全性監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 7 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

