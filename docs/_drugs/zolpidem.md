---
layout: default
title: Zolpidem
parent: 僅模型預測 (L5)
nav_order: 960
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Zolpidem"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia"]
description: "Zolpidem：預測新適應症為Benign paroxysmal torticollis of infancy（證據等級 L5）。香港藥劑製品註冊：19 張（有效 19 張）"
---

# Zolpidem
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Zolpidem: Benign paroxysmal torticollis of infancy
{: .text-alpha }

## 一句話總結

Zolpidem 是一種非苯二氮平類安眠藥，原本用於治療失眠。
需要注意：此預測與原適應症（失眠）本質上相同，屬於對現有用途的確認，並非真正的藥物再利用。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Benign paroxysmal torticollis of infancy |
| TxGNN 預測分數 | 0.9926 |
| 證據等級 | L5（文獻以系統性回顧、網絡統合分析與指引為主，無已完成的 Phase 3 RCT 直接以 Zolpidem 為研究藥物） |
| 香港上市 | 上市中（有效許可證 19 張／共 19 張） |
| 許可證數 | 19 張（有效 19 張） |
| 建議決策 | Proceed with Guardrails |

---

## 為什麼這個預測合理？

Zolpidem 是 GABA-A 受體的正向異位調節劑，對含 α1 次單元的受體有較高親和力，主要產生鎮靜與催眠作用，因此能直接改善入睡困難與睡眠維持困難。根據美國 FDA 核准的 Zolpidem 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Zolpidem 為一種 GABA A 受體正向調節劑，推測其於失眠短期治療的療效，是透過與含 α1 次單元之 GABA A 受體的 benzodiazepine 結合位結合，增加氯離子通道開啟的頻率，進而抑制神經元興奮。」英文原文："Zolpidem is a GABA A receptor positive modulator presumed to exert its therapeutic effects in the short-term treatment of insomnia through binding to the benzodiazepine site of α1 subunit containing GABA A receptors, increasing the frequency of chloride channel opening resulting in the inhibition of neuronal excitation."（[DailyMed: Ambien (zolpidem tartrate) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=747949c5-2c91-4909-8a07-71b6826f8e97)，版本日期 2025-02-07；查閱日期 2026-11-19）。

「入睡與維持睡眠障礙」基本上就是失眠的臨床描述，與 Zolpidem 的原適應症高度重疊。因此 TxGNN 的高分預測，更多反映的是模型正確辨識出既有的適應症。

除此之外，模型還預測了其他兩個適應症，但證據薄弱，目前建議暫緩（Hold）：
- **嬰兒良性陣發性斜頸**：未發現合理的機轉關聯。
- **懼曠症**：只有間接、薄弱的理由。Zolpidem 的 α1 選擇性使其以鎮靜為主，抗焦慮效果極小，標準治療為 SSRI/SNRI 與暴露式認知行為治療，且無支持證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

以下依證據強度優先，列出最相關的 10 篇：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [35843245](https://pubmed.ncbi.nlm.nih.gov/35843245/) | 2022 | 網絡統合分析 | Lancet | 比較各種藥物對成人失眠的急性與長期療效 |
| [27998379](https://pubmed.ncbi.nlm.nih.gov/27998379/) | 2017 | 臨床實務指引 | J Clin Sleep Med | 美國睡眠醫學會針對慢性失眠個別藥物的建議 |
| [31880796](https://pubmed.ncbi.nlm.nih.gov/31880796/) | 2019 | RCT (Phase 3) | JAMA Netw Open | Zolpidem ER 作為對照藥，與 lemborexant 及安慰劑比較，用於老年失眠 |
| [34121443](https://pubmed.ncbi.nlm.nih.gov/34121443/) | 2021 | 網絡統合分析 | J Manag Care Spec Pharm | 比較 lemborexant 與其他失眠治療的療效與安全性 |
| [37549414](https://pubmed.ncbi.nlm.nih.gov/37549414/) | 2023 | Review | J Fam Pract | 失眠處置的回顧與更新，強調失眠應視為獨立疾病治療 |
| [30058034](https://pubmed.ncbi.nlm.nih.gov/30058034/) | 2018 | Review | Drugs Aging | 老年失眠的藥物處置建議 |
| [27751669](https://pubmed.ncbi.nlm.nih.gov/27751669/) | 2016 | Review | Clin Ther | 安眠藥在老年人的安全性與療效回顧 |
| [29487083](https://pubmed.ncbi.nlm.nih.gov/29487083/) | 2018 | Review | Pharmacol Rev | Z 類藥物（含 zolpidem）有療效證據，但有認知損害、耐受性、依賴等副作用 |
| [22424586](https://pubmed.ncbi.nlm.nih.gov/22424586/) | 2012 | Review | Expert Opin Pharmacother | Zolpidem 為美國最常用的安眠藥 |
| [16696581](https://pubmed.ncbi.nlm.nih.gov/16696581/) | 2006 | Review | CNS Drugs | Zolpidem 緩釋劑型針對入睡與睡眠維持困難的療效 |

---

## 香港上市資訊

香港含本藥成分的許可證皆為單方製劑（張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表）。以下列出 5 張主要許可證（資料中未提供劑型與核准適應症文字）：

<!-- review:begin hk-lic-20261201s-zolpidem-1 -->

> **查核更正（2026-12-01）**：原文為「本藥在香港共有 19 張有效單方許可證，無已註銷者。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-zolpidem-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-36433 | STILNOX TAB 10MG | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-56391 | STILNOX CR MODIFIED-RELEASE TAB 6.25MG | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-56392 | STILNOX CR MODIFIED-RELEASE TAB 12.5MG | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-65359 | ZOLPIDEM SANDOZ TABLETS 10MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-61859 | ZOLPIDEM STADA TABLETS 10MG | 單一成分 | STADA PHARMACEUTICALS (ASIA) LIMITED | 有效 |

上表列出其中 5 張（共 19 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-zolpidem-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Zolpidem 在資料中有 19 項註冊，其中 19 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | zolpidem tartrate | 19 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 3 |
| 註冊證持有商 | HIGHBURY PHARMA (HK) LIMITED | 3 |
| 註冊證持有商 | SANOFI HONG KONG LIMITED | 3 |
| 註冊證持有商 | PHARMASON COMPANY LIMITED | 1 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 1 |
| 註冊證持有商 | 其餘 8 項 | 8 |
| 製劑類別 | 單一成分 | 19 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 19 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-zolpidem-1 -->

## 安全性考量

- **知識圖譜標示的相關疾病風險**（來自知識圖譜的藥物－疾病禁忌關聯，並非仿單文字）：焦慮症、神經症、輕度憂鬱症、肝病、膽囊疾病、阻塞性睡眠呼吸中止症、睡眠呼吸中止症候群、先天性中樞低通氣症候群、健忘症、逆行性失憶、物質相關疾患與物質濫用／依賴、注意力不足過動症。
- **藥物交互作用**：共查得 100 筆，以下為主要項目：
  - **重度**：Morphine、Morphine (liposomal)（合併使用有中樞神經與呼吸抑制風險）
  - **中度**：Bupropion、Aprepitant、Dexamethasone、Cimetidine、Clarithromycin、Dronabinol、Nabilone、Metoclopramide、Miconazole、Clotrimazole、Opium 等
- 文獻亦指出 Z 類藥物可能有認知損害、耐受性、停藥後反彈性失眠、跌倒與車禍風險、濫用與依賴，老年人尤需謹慎。

仿單中的警語與禁忌症資料尚未取得，詳細內容請參考原廠仿單。

---

## 結論與下一步

**決策：Proceed with Guardrails**（針對「入睡與維持睡眠障礙」）

**理由：**
- 此適應症與 Zolpidem 原有的失眠適應症本質相同，文獻中有系統性回顧、網絡統合分析與臨床指引支持，且藥品已在香港廣泛上市。但這不屬於真正的藥物再利用，證據也多為間接支持，故以附帶防護措施的方式推進。
- 另兩個預測（嬰兒良性陣發性斜頸、懼曠症）缺乏機轉與證據支持，建議 **Hold**。

**若要推進需要：**
- 取得香港衛生署許可證的核准適應症文字與仿單警語、禁忌症
- 補充詳細的作用機轉（MOA）資料
- 針對老年人、肝病、呼吸功能不全及物質依賴病史族群，建立安全性監測與用藥限制計畫
- 對重度交互作用（如鴉片類藥物）訂定併用管理原則

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ambien (zolpidem tartrate) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=747949c5-2c91-4909-8a07-71b6826f8e97) |
| 2026-12-01 | 「19 張有效單方，無已註銷」→「皆為單方」＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 19 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

