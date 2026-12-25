---
layout: default
title: Doravirine
parent: 僅模型預測 (L5)
nav_order: 293
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Doravirine：預測新適應症為猿猴免疫缺陷病毒感染 (Simian Immunodeficiency Virus Infection)（證據等級 L5）。原適應症：HIV 感染、愛滋病"
monitor_inn: "DORAVIRINE"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Doravirine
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

## Doravirine：從 HIV 感染到猿猴免疫缺陷病毒感染
{: .text-alpha }

## 一句話總結

Doravirine 是一種非核苷類逆轉錄酶抑制劑，原本用於治療 HIV 感染與愛滋病。
TxGNN 模型預測它可能對**猿猴免疫缺陷病毒感染 (Simian Immunodeficiency Virus Infection)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇間接相關文獻**，證據相當薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | HIV 感染、愛滋病 |
| 預測新適應症 | 猿猴免疫缺陷病毒感染 (Simian Immunodeficiency Virus Infection) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Doravirine 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Doravirine為一種抗反轉錄病毒藥物。[…] Doravirine為一種吡啶酮類HIV-1非核苷反轉錄酶抑制劑，透過非競爭性抑制HIV-1反轉錄酶（RT）而抑制HIV-1複製。在生化試驗中，doravirine對重組野生型HIV-1 RT之RNA依賴性DNA聚合作用的50%抑制濃度（IC 50 ）為12.2±2.0 nM（n=3）。」英文原文："Doravirine is an antiretroviral drug. […] Doravirine is a pyridinone non-nucleoside reverse transcriptase inhibitor of HIV-1 and inhibits HIV-1 replication by non-competitive inhibition of HIV-1 reverse transcriptase (RT). The inhibitory concentration at 50% (IC 50 ) of doravirine for RNA-dependent DNA polymerization of recombinant wild-type HIV-1 RT in a biochemical assay was 12.2±2.0 nM (n=3)."（[DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25)，版本日期 2026-07-09；查閱日期 2026-11-19）。根據已知資訊，Doravirine 屬於非核苷類逆轉錄酶抑制劑（NNRTI），已核准用於 HIV-1 感染。SIV 與 HIV 同屬慢病毒，都依賴逆轉錄酶複製，因此從機轉上抑制逆轉錄酶有一定的理論合理性。

不過需要留意幾點限制：
- NNRTI 對 HIV-2 及部分 SIV 株的活性普遍有限。
- 本次沒有任何 doravirine 針對 SIV 的資料。
- 高分預測很可能只是反映它與原本 HIV 適應症的高度相似。
- SIV 是動物或研究模型疾病，並非人類臨床適應症。

另外，同一預測清單中還有兩項較低優先的預測：
- **貓後天免疫缺乏症候群 (FIV)**：證據等級 L5，無任何試驗或文獻，NNRTI 對 FIV 活性普遍不佳，屬獸醫領域。
- **伴隨共濟失調步態、無語言能力及皮質白質減少的神經發育障礙**：證據等級 L5，未找到合理機轉連結，高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31658118](https://pubmed.ncbi.nlm.nih.gov/31658118/) | 2020 | Review | Current Opinion in HIV and AIDS | 探討 islatravir（另一種逆轉錄酶移位抑制劑）在 HIV-1 治療與預防的角色；並非 doravirine 或 SIV 的直接證據 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66558 | PIFELTRO TABLETS 100MG | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |
| HK-66557 | DELSTRIGO TABLETS | 複方 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |

<!-- licenses:end -->

上表許可證中 PIFELTRO TABLETS 100MG 為單一成分，DELSTRIGO TABLETS 為複方（doravirine、lamivudine、tenofovir disoproxil fumarate），持有者為 Merck Sharp & Dohme (Asia) Ltd；狀態見表中「狀態」欄。

<!-- review:begin hk-lic-20261124b-doravirine-1 -->

> **查核更正（2026-11-24）**：原文為「兩張許可證均為單一成分、有效，持有者為 Merck Sharp & Dohme (Asia) Ltd。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證包括單一成分與複方製劑；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-doravirine-1 -->

---

<!-- review:begin hk-lf-20261225-doravirine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Doravirine 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | doravirine | 1 |
| 有效成分組合（註冊名單原文） | doravirine; lamivudine; tenofovir disoproxil fumarate | 1 |
| 註冊證持有商 | MERCK SHARP & DOHME (ASIA) LTD | 2 |
| 製劑類別 | 單一成分 | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-doravirine-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共收錄 59 筆交互作用，以下為其中較重要者：
  - **主要 (Major)**：Dexamethasone、Lumacaftor
  - **中度 (Moderate)**：Glycerol phenylbutyrate、Metreleptin、Troglitazone、Deferasirox、Praziquantel、Griseofulvin
  - 其餘多為輕微 (Minor) 等級，例如 Aprepitant、Cimetidine、Clarithromycin、Fluconazole 等。

其他警語與禁忌症資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測的新適應症為動物或研究模型疾病，不是人類臨床適應症，且缺乏 doravirine 專屬的 SIV 研究。
- 唯一的文獻是關於另一種藥物的綜述，證據等級僅為 L4，其餘預測則為 L5。

**若要推進需要：**
- 補齊詳細的作用機轉資料，並確認 doravirine 對 SIV 株的體外活性。
- 進行前臨床（體外或動物模型）研究，驗證抗 SIV 效果。
- 釐清此預測是否有研究或轉譯價值；若無，建議把資源放在 HIV 領域內的相關用途。
- 取得香港衛生署核准仿單，補足警語與禁忌症。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25) |
| 2026-11-24 | 「兩張許可證均為單一成分、有效，持有者為 Merck Sharp & Dohme 」→「上表許可證中 PIFELTRO TABLETS 100MG 」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

