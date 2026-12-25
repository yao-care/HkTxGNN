---
layout: default
title: Vitamin A
parent: 僅模型預測 (L5)
nav_order: 939
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Vitamin A"
predicted_indications: ["congenital prothrombin deficiency", "biotin metabolic disease", "non-syndromic esophageal malformation", "injury", "cell proliferation disorder", "segmental odontomaxillary dysplasia", "florid cemento-osseous dysplasia", "perinatal disease", "disease by subcellular system affected", "radiation or chemically induced disorder"]
description: "Vitamin A：預測新適應症為先天性凝血酶原缺乏症 (congenital prothrombin deficiency)（證據等級 L5）。香港藥劑製品註冊：8 張（有效 8 張）"
---

# Vitamin A
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## Vitamin A: 先天性凝血酶原缺乏症 (congenital prothrombin deficiency)
{: .text-alpha }

## 一句話總結

Vitamin A（維生素 A）原本用於治療維生素缺乏症與維生素 A 缺乏症。
TxGNN 模型預測分數最高的新適應症是**先天性凝血酶原缺乏症 (Congenital Prothrombin Deficiency)**，但目前**沒有任何臨床試驗或文獻**支持，生物學上也不合理。
本報告另整理證據相對較多的「**圍產期疾病 (Perinatal Disease)**」（極低出生體重早產兒）與「**損傷 (Injury)**」方向，供參考。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 先天性凝血酶原缺乏症 (congenital prothrombin deficiency) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5（僅有模型預測） |
| 香港上市 | 上市中（有效許可證 8 張／共 8 張） |
| 許可證數 | 8 張（有效 8 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。已知維生素 A 及其代謝物（視黃酸）透過 RAR/RXR 核受體調節細胞分化、增殖與上皮組織維持，並為視覺所必需。

就排名第一的先天性凝血酶原缺乏症而言，這項預測**在生物學上不合理**。凝血酶原的合成依賴維生素 K 的 γ-羧化作用，與維生素 A 無已知關聯；此病是 F2 基因缺陷所致，補充維生素 A 不太可能有效。此高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

其他預測中，機轉較具支持的是：
- **圍產期疾病**：維生素 A 對肺上皮發育與修復必要，早產兒體內儲備不足，與支氣管肺發育不良 (BPD) 風險相關。
- **損傷**：視黃醇訊號支持上皮再生、膠原合成與發炎調節（傷口癒合）。

---

## 臨床試驗證據

排名第一的預測（先天性凝血酶原缺乏症）：目前無相關臨床試驗登記。

以下為證據較多的替代方向的試驗：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT01203488](https://clinicaltrials.gov/study/NCT01203488) | Phase 1/2 | 完成 | 807 | 極低出生體重兒給予較高劑量維生素 A，評估無 BPD 存活率與敗血症風險（損傷方向） |
| [NCT02102711](https://clinicaltrials.gov/study/NCT02102711) | 未分期 | 完成 | 62 | 體重 <1500 g 新生兒口服維生素 A，預防 BPD 與早產兒視網膜病變（損傷方向） |
| [NCT01115478](https://clinicaltrials.gov/study/NCT01115478) | 未分期 | 完成 | 2500 | 鋅和/或維生素 A 補充，降低妊娠期胎盤瘧疾及不良妊娠結果（圍產期方向，僅間接相關） |
| [NCT04000789](https://clinicaltrials.gov/study/NCT04000789) | 未分期 | 未知 | 96 | 維生素 A + E + 玻尿酸滴眼液用於糖尿病視網膜病變患者的乾眼（細胞增生異常方向，相關性低） |

---

## 文獻證據

排名第一的預測：目前無相關文獻。

以下為替代方向中較具代表性的文獻：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [27552058](https://pubmed.ncbi.nlm.nih.gov/27552058/) | 2016 | 系統性回顧/Meta 分析 | Cochrane Database Syst Rev | 極低出生體重兒補充維生素 A，預防死亡與短、長期併發症 |
| [21975731](https://pubmed.ncbi.nlm.nih.gov/21975731/) | 2011 | 系統性回顧/Meta 分析 | Cochrane Database Syst Rev | 同上（早期版本），維生素 A 與慢性肺病風險 |
| [17943744](https://pubmed.ncbi.nlm.nih.gov/17943744/) | 2007 | 系統性回顧/Meta 分析 | Cochrane Database Syst Rev | 同上（早期版本） |
| [25222155](https://pubmed.ncbi.nlm.nih.gov/25222155/) | 2014 | Review | JAMA Pediatrics | 維生素 A 不足與支氣管肺發育不良風險 |
| [34105132](https://pubmed.ncbi.nlm.nih.gov/34105132/) | 2021 | Meta 分析 | J Spec Oper Med | 維生素 A 攝取與骨折風險的關聯（安全性訊號） |
| [31697447](https://pubmed.ncbi.nlm.nih.gov/31697447/) | 2019 | Review | Nutr Clin Pract | 維生素 A 與傷口癒合 |
| [34181622](https://pubmed.ncbi.nlm.nih.gov/34181622/) | 2021 | Review | Plast Reconstr Surg | 傷口護理的營養介入；維生素與礦物質證據有限 |
| [40901583](https://pubmed.ncbi.nlm.nih.gov/40901583/) | 2025 | Review | World J Hepatol | 維生素 A 毒性與肝臟病變 |
| [29173522](https://pubmed.ncbi.nlm.nih.gov/29173522/) | 2017 | Review | Gastroenterol Clin North Am | 發炎性腸道疾病的維生素與礦物質；維生素 A 結果不如預期 |

---

<!-- review:begin hk-lt-20261225-vitamin_a-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Vitamin A 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04900415](https://clinicaltrials.gov/study/NCT04900415) | Olfactory and Neurosensory Rehabilitation in COVID-19-related Olfactory Dysfunction | Phase 2 | Unknown | 25 | Pamela Youde Nethersole Eastern Hospital · The University of Hong Kong, Queen Mary Hospital | 2020-07-22 – 2021-06-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-vitamin_a-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61308 | VITAMIN A&D CAP | 複方 | DCH AURIGA (HONG KONG) LIMITED - UNIVERSAL DIVISION | 有效 |
| HK-36206 | VITALIPID N ADULT INJ | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-36205 | VITALIPID N INFANT INJ | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-56452 | CERNEVIT FOR INJ | 複方 | BAXTER HEALTHCARE LIMITED | 有效 |
| HK-01178 | POLIBABY CREAM | 複方 | SATO PHARMACEUTICAL (HK) CO LTD | 有效 |

上表列出其中 5 張（共 8 張）。

<!-- licenses:end -->

另有 3 張許可證（含本藥成分的許可證皆為複方，張數與狀態見本頁快速總覽）：獸用注射液 ADECON、AMINOLEBAN EN POWDER 與 AMINOLEBAN ORAL POWDER。

<!-- review:begin hk-lic-20261124d-vitamin_a-1 -->

> **查核更正（2026-11-24）**：原文為「（共 8 張，皆為有效單方）」。已更正：依衞生署藥物辦公室註冊名單的成分欄（activeIng，以「;」分隔），原句的單一成分／複方說法跟註冊名單不符（事實層原本以「;;」切成分，每張都算成單一成分；2026-11-24 起依本站成分欄切分）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124d-vitamin_a-1 -->

---

<!-- review:begin hk-lf-20261225-vitamin_a-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Vitamin A 在資料中有 8 項註冊，其中 8 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ergocalciferol; phytomenadione; vitamin A; vitamin E | 2 |
| 有效成分組合（註冊名單原文） | colecalciferol; vitamin A | 1 |
| 有效成分組合（註冊名單原文） | colecalciferol; vitamin A acetate; vitamin E acetate | 1 |
| 有效成分組合（註冊名單原文） | diphenhydramine; ergocalciferol; triclocarban; vitamin A; zinc oxide | 1 |
| 有效成分組合（註冊名單原文） | ascorbic acid; biotin; cocarboxylase tetrahydrate; colecalciferol; cyanocobalamin; folic acid; glycine; glycocholic acid; nicotinamide; pantothenic acid; pyridoxine hydrochloride; retinol (as palmitate); riboflavin; soya phosphatides; vitamin E (as dl-alpha tocopherol) | 1 |
| 有效成分組合（註冊名單原文） | arginine hydrochloride; biotin; bisbentiamine; calcium glycerophosphate; calcium pantothenate; choline bitartrate; copper sulfate; cyanocobalamin; dextrin; ergocalciferol; folic acid; gelatin hydrolysate; histidine hydrochloride; isoleucine; leucine; lysine hydrochloride; magnesium sulfate; manganese sulfate; nicotinamide; phytomenadione; potassium chloride; potassium iodide; pyridoxine hydrochloride; riboflavin; rice bran oil; sodium ascorbate; sodium dihydrogen phosphate dihydrate; sodium ferrous citrate; threonine; tryptophan; valine; vitamin A; vitamin E (as tocoferil acetate); zinc sulfate | 1 |
| 有效成分組合（註冊名單原文） | 其餘 1 項 | 1 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 2 |
| 註冊證持有商 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 2 |
| 註冊證持有商 | DCH AURIGA (HONG KONG) LIMITED - UNIVERSAL DIVISION | 1 |
| 註冊證持有商 | WAI LUNG HONG AGRIBUSINESS LTD | 1 |
| 註冊證持有商 | SATO PHARMACEUTICAL (HK) CO LTD | 1 |
| 註冊證持有商 | 其餘 1 項 | 1 |
| 製劑類別 | 複方 | 8 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 8 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-vitamin_a-1 -->

## 安全性考量

- **知識圖譜標示的禁忌/慎用疾病**（非仿單內容）：腎臟疾病、肝臟疾病、膽囊疾病、消化性潰瘍、結節病、高鈣血症、腎鈣化症、腎結石、鐵代謝疾病（血色素沉著症等）、威爾森氏症、潰瘍性結腸炎、發炎性腸道疾病、溶血性貧血、鐮刀型貧血、維生素過多症等。
- **藥物交互作用**：共 68 筆，主要包括：
  - 重度：Isotretinoin、Acitretin、Tretinoin（視黃酸類，疊加毒性）；Doxycycline、Tetracycline、Minocycline、Omadacycline、Demeclocycline、Eravacycline、Oxytetracycline、Sarecycline（四環黴素類）
  - 中度：Bexarotene、Cholestyramine、Colesevelam、Colestipol、Sevelamer、Selpercatinib
  - 輕度：Orlistat
- **文獻中的安全訊號**：高劑量與骨折風險（PMID 34105132）及肝毒性（PMID 40901583）；過量維生素 A 亦具致畸性。

仿單的警語與禁忌資料目前缺乏，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 排名第一的預測（先天性凝血酶原缺乏症）無任何研究支持，且機轉上不合理；此分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。
- 證據較多的是早產兒（圍產期）方向，但屬既有用途的劑量、途徑與族群優化問題，不是真正的新適應症，且效益有限。

**若要推進需要：**
- 取得香港仿單的警語、禁忌與核准適應症文字
- 補齊作用機轉 (MOA) 資料
- 若聚焦早產兒 BPD，需比較劑量、給藥途徑（如肌肉注射的可行性）與目標族群
- 針對骨骼、肝臟毒性及與視黃酸類、四環黴素類藥物的交互作用，制定監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「（共 8 張，皆為有效單方）」→「（含本藥成分的許可證皆為複方，張數與狀態」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 8 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

