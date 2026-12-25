---
layout: default
title: Piperacillin
parent: 僅模型預測 (L5)
nav_order: 704
evidence_level: L5
indication_count: 8
monitor_inn: "PIPERACILLIN"
predicted_indications: ["rheumatoid arthritis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "sclerosing cholangitis", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies", "diabetic nephropathy", "WHIM syndrome"]
last_modified_at: 2026-11-24
description: "Piperacillin：預測新適應症為類風濕性關節炎 (Rheumatoid Arthritis)（證據等級 L5）。原適應症：香港許可證資料中未載明核准適應症文字"
---

# Piperacillin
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

## Piperacillin：從細菌感染到類風濕性關節炎（預測）
{: .text-alpha }

## 一句話總結

Piperacillin 是一種 β-內醯胺類抗生素，在香港已有多張單一成分許可證登記上市。
TxGNN 模型預測它可能對**類風濕性關節炎 (Rheumatoid Arthritis)** 有效，但目前**沒有任何臨床試驗**，檢索到的 15 篇文獻皆為個案報告或不直接研究此疾病的文獻，**證據等級僅為 L5**。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料中未載明核准適應症文字 |
| 預測新適應症 | 類風濕性關節炎 (Rheumatoid Arthritis) |
| TxGNN 預測分數 | 0.9994 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 14 張／共 14 張） |
| 許可證數 | 14 張（有效 14 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Piperacillin 作用機轉（非官方翻譯）：「細菌青黴素結合蛋白抑制劑」。英文原文："Bacterial penicillin-binding protein inhibitor"（[ChEMBL CHEMBL1200820 (piperacillin sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200820)，CC BY-SA 3.0；查閱日期 2026-12-01）。Piperacillin 屬於 β-內醯胺類（青黴素類）抗生素，一般認為其作用是抑制細菌細胞壁合成，並未知有與類風濕性關節炎相關的免疫調節活性。

整體評估是：**目前找不到合理的機轉連結**。此分數來自 TxGNN 模型（深度學習），較可能反映模型學到的相關疾病之間的相似性，而非生物學證據。檢索到的文獻多為類風濕性關節炎患者（常使用 methotrexate 或免疫抑制劑）發生感染或藥物不良反應的個案，類風濕性關節炎只是共病背景，並非 piperacillin 的治療標的。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下文獻皆未直接研究 piperacillin 治療類風濕性關節炎。依規則優先列出研究設計較強者，其餘多為個案報告：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [33987340](https://pubmed.ncbi.nlm.nih.gov/33987340/) | 2021 | 世代研究 | Annals of Translational Medicine | 評估抗生素相關藥物性肝損傷的比例與臨床特徵，與類風濕性關節炎療效無關 |
| [41257433](https://pubmed.ncbi.nlm.nih.gov/41257433/) | 2026 | 世代研究 | British Journal of Clinical Pharmacology | 建立接受 ampicillin/sulbactam 或 piperacillin/tazobactam 者嗜酸性白血球增多的預測模型 |
| [40119266](https://pubmed.ncbi.nlm.nih.gov/40119266/) | 2025 | 個案報告/回顧 | BMC Infectious Diseases | 抗藥性 Edwardsiella tarda 引起敗血性休克 |
| [37599303](https://pubmed.ncbi.nlm.nih.gov/37599303/) | 2023 | 個案報告 | Orthopadie | 類風濕性關節炎患者人工膝關節感染 Haemophilus influenzae，曾以 piperacillin/tazobactam 治療肺炎 |
| [41268563](https://pubmed.ncbi.nlm.nih.gov/41268563/) | 2025 | 個案報告 | Frontiers in Immunology | 長期免疫抑制的類風濕性關節炎患者發生大腸桿菌引起的非典型丹毒 |
| [22605835](https://pubmed.ncbi.nlm.nih.gov/22605835/) | 2012 | 個案報告 | BMJ Case Reports | 使用 etanercept 的類風濕性關節炎患者發生化膿性心包炎，經驗性使用 piperacillin-tazobactam |
| [38343452](https://pubmed.ncbi.nlm.nih.gov/38343452/) | 2024 | 個案報告 | Proceedings (Baylor Univ. Med. Center) | 低劑量 methotrexate 毒性導致全血球減少，以 leucovorin 解救 |
| [34178513](https://pubmed.ncbi.nlm.nih.gov/34178513/) | 2021 | 個案報告 | Cureus | 低劑量 methotrexate 引起全血球減少 |
| [36945293](https://pubmed.ncbi.nlm.nih.gov/36945293/) | 2023 | 個案報告 | Cureus | 緩解 9 年的類風濕性關節炎患者出現反覆胸水 |
| [1921823](https://pubmed.ncbi.nlm.nih.gov/1921823/) | 1991 | 個案報告 | Medical Journal of Australia | methotrexate 意外過量後全血球減少 |

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑（張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表），其中多數為 piperacillin 與 tazobactam 的組合注射劑產品。以下列出 5 張，列表之外尚有其他許可證。許可證資料中未載明劑型與核准適應症文字。

<!-- review:begin hk-lic-20261124b-piperacillin-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 14 張有效許可證，皆為單一成分登記，其中多數為 piperacillin 與 tazobactam 的組合注射劑產品。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證包括單一成分與複方製劑；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-piperacillin-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-56958 | PIPERACILLIN SODIUM FOR INJ. 4G | 單一成分 | JINDUN PHARMA (H.K.) LIMITED | 有效 |
| HK-58094 | TAZOCIN FOR INJ 4.5G | 複方 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-49703 | TAZOCIN FOR INJ 4.5G | 複方 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-60314 | PYBACTAM 4.5G POWDER FOR SOLN FOR INJ/INF | 複方 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-65419 | PIPERACILLIN/TAZOBACTAM KABI POWDER FOR SOLUTION FOR INFUSION 4G/0.5G | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 14 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-piperacillin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Piperacillin 在資料中有 14 項註冊，其中 14 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | piperacillin (as sodium); tazobactam (as sodium) | 13 |
| 有效成分組合（註冊名單原文） | piperacillin (as sodium) | 1 |
| 註冊證持有商 | JINDUN PHARMA (H.K.) LIMITED | 3 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 2 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 2 |
| 註冊證持有商 | AUROBINDO PHARMA LIMITED | 2 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 2 |
| 註冊證持有商 | 其餘 3 項 | 3 |
| 製劑類別 | 複方 | 13 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 14 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-piperacillin-1 -->

## 安全性考量

- **藥物交互作用**：已查得 81 筆交互作用紀錄，其中較重要者如下：
  - 重大 (Major)：Vancomycin
  - 中度 (Moderate)：Doxycycline、Tetracycline、Minocycline、Kanamycin、Streptomycin、Picosulfuric acid
  - 輕微 (Minor)：Clarithromycin

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型計算，沒有任何臨床試驗，文獻中也沒有直接研究 piperacillin 治療類風濕性關節炎者，證據等級為 L5。
- 機轉上無合理連結，高分較可能反映網絡鄰近性。其餘預測疾病（如罕見遺傳症候群、硬化性膽管炎、糖尿病腎病變、WHIM 症候群）同樣缺乏支持證據，目前皆不建議推進。

**若要推進需要：**
- 取得 piperacillin 的作用機轉資料，並檢視是否有任何與類風濕性關節炎相關的免疫調節證據。
- 取得香港許可證的核准適應症與仿單警語、禁忌症。
- 先有體外或動物模型的前臨床研究，再考慮是否值得設計臨床試驗。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 14 張有效許可證，皆為單一成分登記，其中多數為 piperacill」→「香港含本藥成分的許可證包括單一成分與複方製劑（張數與有效張數」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200820 (piperacillin sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200820) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 14 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

