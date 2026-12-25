---
layout: default
title: Biotin
parent: 僅模型預測 (L5)
nav_order: 123
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Biotin：預測新適應症為消化不良 (Dyspepsia)（證據等級 L5）。原適應症：營養性生物素缺乏症"
monitor_inn: "BIOTIN"
predicted_indications: ["dyspepsia", "gastroparesis (disease)"]
---

# Biotin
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

## Biotin：從營養性生物素缺乏症到消化不良
{: .text-alpha }

## 一句話總結

Biotin（生物素）是一種水溶性維生素，原本用於治療營養性生物素缺乏症。
TxGNN 模型預測它可能對**消化不良 (Dyspepsia)** 有效，但目前**沒有臨床試驗**，僅有 **6 篇相關度偏低的文獻**，且無一直接評估生物素治療消化不良，證據相當薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 營養性生物素缺乏症 |
| 預測新適應症 | 消化不良 (Dyspepsia) |
| TxGNN 預測分數 | 0.9943 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。已知生物素是多種羧化酶的輔因子，參與碳水化合物、脂肪及胺基酸代謝，缺乏時可能出現腸胃道症狀。

因此，兩者之間最多只存在**間接關聯**：補充生物素可能改善與缺乏相關的腸胃不適。但這不等於對功能性消化不良有治療效果。目前取得的文獻主要涉及生物素缺乏、大腸急躁症的胃內分泌細胞、腸道菌群及幽門螺旋桿菌胃炎，沒有任何一篇評估生物素用於治療消化不良。

TxGNN 模型（深度學習）的高分可能反映模型在相關疾病之間學到的相似性，而非生物學證據，仍需驗證。

另外，排名第二的預測為**輕癱 (Gastroparesis)**（分數 0.9942），同樣沒有臨床試驗或文獻支持，也無法從現有資料建立生物素與胃動力之間的合理關聯。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [15863846](https://pubmed.ncbi.nlm.nih.gov/15863846/) | 2005 | Case report | The Journal of Dermatology | 5 個月大嬰兒因新生兒期被診斷為消化不良而僅以胺基酸配方奶餵養，出現生物素缺乏（落髮、皮膚炎），血清與尿液生物素偏低 |
| [21695955](https://pubmed.ncbi.nlm.nih.gov/21695955/) | 2011 | Review | Eksperimental'naia i klinicheskaia gastroenterologiia | 含菊糖、寡果糖及多種維生素（含生物素）的複方補充品，用於支氣管肺疾病患者抗生素治療期間的腸道菌群調整，非單用生物素 |
| [25110039](https://pubmed.ncbi.nlm.nih.gov/25110039/) | 2014 | Cohort | Int J Mol Med | 探討大腸急躁症患者的胃竇內分泌細胞，與生物素無關 |
| [24891930](https://pubmed.ncbi.nlm.nih.gov/24891930/) | 2014 | Cohort | World J Gastrointest Endosc | 探討大腸急躁症患者胃泌酸黏膜的內分泌細胞，與生物素無關 |
| [11304845](https://pubmed.ncbi.nlm.nih.gov/11304845/) | 2001 | Cohort | J Clin Pathol | 探討幽門螺旋桿菌胃炎中 IL-10 的細胞來源與作用，與生物素無關 |
| [10354275](https://pubmed.ncbi.nlm.nih.gov/10354275/) | 1999 | Cohort | Kidney Int | 探討 IgA 腎病變患者的小腸 T 細胞與壓力蛋白，與生物素無關 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-17391 | HUAZIN INJ | 複方 | WILCOME PHARMACEUTICAL CO LTD | 有效 |
| HK-36207 | SOLUVIT N INJ | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-56452 | CERNEVIT FOR INJ | 複方 | BAXTER HEALTHCARE LIMITED | 有效 |
| HK-52479 | AMINOLEBAN EN POWDER | 複方 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 有效 |
| HK-54177 | AMINOLEBAN ORAL POWDER | 複方 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-biotin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Biotin 在資料中有 5 項註冊，其中 5 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | DL-methionine; biotin; chlorphenamine maleate; nicotinamide; pyridoxine hydrochloride; riboflavin | 1 |
| 有效成分組合（註冊名單原文） | biotin; cyanocobalamin; folic acid; nicotinamide; pyridoxine hydrochloride; riboflavin sodium phosphate; sodium ascorbate; sodium pantothenate; thiamine nitrate | 1 |
| 有效成分組合（註冊名單原文） | ascorbic acid; biotin; cocarboxylase tetrahydrate; colecalciferol; cyanocobalamin; folic acid; glycine; glycocholic acid; nicotinamide; pantothenic acid; pyridoxine hydrochloride; retinol (as palmitate); riboflavin; soya phosphatides; vitamin E (as dl-alpha tocopherol) | 1 |
| 有效成分組合（註冊名單原文） | arginine hydrochloride; biotin; bisbentiamine; calcium glycerophosphate; calcium pantothenate; choline bitartrate; copper sulfate; cyanocobalamin; dextrin; ergocalciferol; folic acid; gelatin hydrolysate; histidine hydrochloride; isoleucine; leucine; lysine hydrochloride; magnesium sulfate; manganese sulfate; nicotinamide; phytomenadione; potassium chloride; potassium iodide; pyridoxine hydrochloride; riboflavin; rice bran oil; sodium ascorbate; sodium dihydrogen phosphate dihydrate; sodium ferrous citrate; threonine; tryptophan; valine; vitamin A; vitamin E (as tocoferil acetate); zinc sulfate | 1 |
| 有效成分組合（註冊名單原文） | arginine (as hydrochloride); biotin; calcium glycerophosphate; calcium pantothenate; choline bitartrate; colecalciferol; copper sulfate pentahydrate; cyanocobalamin; dextrin; folic acid; gelatin hydrolysate; histidine hydrochloride; isoleucine; leucine; lysine hydrochloride; magnesium sulphate heptahydrate; manganese sulfate monohydrate; nicotinic acid; phytomenadione; potassium acetate; potassium chloride; potassium dihydrogen phosphate; potassium iodide; pyridoxine hydrochloride; riboflavin; rice bran oil; sodium ascorbate; sodium ferrous citrate; thiamine hydrochloride; threonine; tryptophan; valine; vitamin A; vitamin E (as dl-alpha tocoferil acetate); zinc sulfate heptahydrate | 1 |
| 註冊證持有商 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 2 |
| 註冊證持有商 | WILCOME PHARMACEUTICAL CO LTD | 1 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 1 |
| 註冊證持有商 | BAXTER HEALTHCARE LIMITED | 1 |
| 製劑類別 | 複方 | 5 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 5 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-biotin-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自知識圖譜關聯，並非仿單內容，僅供參考）：腎臟病、腎結石、急性尿酸腎病變、高鈣血症、副甲狀腺功能亢進、纖維性骨炎、腎鈣質沉著症、磷代謝疾病、類肉瘤病、輸尿管積膿、便秘、溶骨性骨轉移病灶。

其他安全性資訊（警語、禁忌、藥物交互作用）請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自 TxGNN 模型分數，沒有臨床試驗，現有文獻也未評估生物素對消化不良的治療效果，證據等級為 L5。
- 作用機轉資料缺乏，且仿單的警語與禁忌資料尚未取得，無法進行安全性篩選。

**若要推進需要：**
- 取得生物素的作用機轉資料，釐清與消化不良的機轉關聯
- 下載並解析香港衛生署的仿單，補齊警語、禁忌與核准適應症
- 針對生物素與功能性消化不良進行系統性文獻回顧，確認是否存在直接證據
- 確認給藥途徑與劑型是否適合此新適應症（目前香港許可證多為注射劑與複方營養產品）
- 若有初步證據，再設計小型探索性臨床研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 5 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

