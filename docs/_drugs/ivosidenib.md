---
layout: default
title: Ivosidenib
parent: 僅模型預測 (L5)
nav_order: 495
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Ivosidenib：預測新適應症為bulbar polio（延髓型小兒麻痺）（證據等級 L5）。原適應症：骨髓性白血病、急性骨髓性白血病（AML）及其多種亞型"
monitor_inn: "IVOSIDENIB"
predicted_indications: ["bulbar polio"]
---

# Ivosidenib
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Ivosidenib：從急性骨髓性白血病到 bulbar polio（延髓型小兒麻痺）
{: .text-alpha }

## 一句話總結

Ivosidenib 是一種口服藥物，原本用於急性骨髓性白血病（AML）及相關骨髓性腫瘤的治療。
TxGNN 模型對 **bulbar polio（延髓型小兒麻痺）** 給出高預測分數，但目前**沒有任何臨床試驗或文獻**支持，且機轉上找不到合理的關聯，應視為模型的預測假象。
排名較後但生物學上較合理的方向，是**烷化劑或放射線相關的 AML／骨髓增生異常症候群**，這兩者其實屬於原適應症的亞型。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 骨髓性白血病、急性骨髓性白血病（AML）及其多種亞型（資料中未提供香港許可證的核准適應症文字） |
| 預測新適應症 | bulbar polio（延髓型小兒麻痺） |
| TxGNN 預測分數 | 0.9931 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ivosidenib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ivosidenib是一種小分子抑制劑，作用標靶為突變型異檸檬酸脫氫酶1（IDH1）。在AML患者中，易感IDH1突變的定義為：導致白血病細胞內2-羥基戊二酸（2-HG）水平升高的突變，且其療效可通過以下方式預測：1）使用ivosidenib建議劑量可達到具臨床意義的緩解，及/或2）根據經驗證的方法，在建議劑量下可維持的ivosidenib濃度能抑制突變型IDH1酶活性。」英文原文："Ivosidenib is a small molecule inhibitor that targets the mutant isocitrate dehydrogenase 1 (IDH1) enzyme. In patients with AML, susceptible IDH1 mutations are defined as those leading to increased levels of 2-hydroxyglutarate (2-HG) in the leukemia cells and where efficacy is predicted by 1) clinically meaningful remissions with the recommended dose of ivosidenib and/or 2) inhibition of mutant IDH1 enzymatic activity at concentrations of ivosidenib sustainable at the recommended dosage according to validated methods."（[DailyMed: Tibsovo (ivosidenib) prescribing information, Servier Pharmaceutical LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=65d254c0-67ad-42c4-b972-ad463b755b2d)，版本日期 2025-12-22；查閱日期 2026-11-19）。不過，Ivosidenib 已知是**突變型 IDH1（異檸檬酸脫氫酶 1）抑制劑**，能降低 IDH1 突變癌症中的致癌代謝物 2-羥基戊二酸（2-HG），進而促進白血病母細胞分化。

**Bulbar polio 這個預測缺乏合理性。** 它是由脊髓灰質炎病毒感染運動神經元所造成的急性病毒性神經疾病，不涉及 IDH1 突變或相關代謝路徑。0.9931 的高分來自 TxGNN 模型（深度學習），可能反映模型從相關疾病間學到的相似性，而非生物學證據，且沒有任何臨床試驗或文獻佐證。

**較合理的方向是排名第 2、第 3 的預測：**

這兩者都屬於治療相關的骨髓性腫瘤，與原適應症清單中的「治療相關 AML 與 MDS」高度重疊。若腫瘤帶有 IDH1 突變，Ivosidenib 促進骨髓分化的機轉理論上適用。這比較像是原適應症的子集，而非真正的藥物再利用。目前也沒有直接證據支持這兩個亞型，只能由相近的已核准適應症間接推論。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68831 | TIBSOVO FILM-COATED TABLETS 250MG | 單一成分 | SERVIER HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-ivosidenib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ivosidenib 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ivosidenib | 1 |
| 註冊證持有商 | SERVIER HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ivosidenib-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（突變型 IDH1 抑制劑），非傳統細胞毒性化療 |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

---

## 安全性考量

- **藥物交互作用**：資料庫共收錄 100 筆交互作用，以下列出部分。
  - **嚴重（Major）**：Aprepitant、Clarithromycin、Dolasetron、Palonosetron、Cisapride、Granisetron、Levofloxacin
  - **中度（Moderate）**：Famotidine、Loperamide、Bisacodyl、Saxagliptin、Linagliptin、Eliglustat，以及多種瀉劑（如 Lactulose、Lactitol、Castor oil、Glycerin、Sodium sulfate、Picosulfuric acid、Polyethylene glycol）
  - 嚴重等級的藥物中，多數為止吐藥與會延長 QT 間期的藥物，使用時須留意心電圖相關風險。

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 排名第 1 的 bulbar polio 預測沒有任何臨床試驗或文獻，機轉上也沒有關聯，僅有模型預測（L5），不建議推進。
- 烷化劑與放射線相關的 AML／MDS 生物學上合理（L4），但本質上屬於原適應症的子集，並非新的再利用機會，且缺乏直接證據。

**若要推進需要：**
- 取得香港仿單的警語與禁忌症，完成安全性篩選（目前為阻斷性資料缺口）。
- 補充 DrugBank 的作用機轉資料。
- 若關注治療相關 AML／MDS，需蒐集 IDH1 突變患者在這些病因下的臨床證據，並確認是否已涵蓋於現有核准適應症內。
- 取得香港許可證的核准適應症文字，以確認實際上市範圍。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tibsovo (ivosidenib) prescribing information, Servier Pharmaceutical LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=65d254c0-67ad-42c4-b972-ad463b755b2d) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

