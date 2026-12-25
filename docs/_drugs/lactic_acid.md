---
layout: default
title: Lactic Acid
parent: 僅模型預測 (L5)
nav_order: 502
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Lactic Acid：預測新適應症為非典型主動脈縮窄 (Atypical coarctation of aorta)（證據等級 L5）。原適應症：資料未載明"
monitor_inn: "Lactic acid"
predicted_indications: ["atypical coarctation of aorta", "aortic malformation", "non-syndromic esophageal malformation", "amenorrhea (disease)", "dry eye syndrome"]
---

# Lactic Acid
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Lactic acid：從（原適應症未載明）到非典型主動脈縮窄
{: .text-alpha }

## 一句話總結

Lactic acid（乳酸）是人體內源性代謝物，在香港有含本藥成分的許可證（皆為複方；張數見本頁快速總覽與「香港上市資訊」的許可證表），但本次整理的資料中未載明核准適應症。
TxGNN 模型預測它可能對**非典型主動脈縮窄 (atypical coarctation of aorta)** 有效，但目前**沒有任何臨床試驗與相關文獻**支持，僅為模型預測（L5）。

<!-- review:begin hk-lic-20261124b-lactic_acid-1 -->

> **查核更正（2026-11-24）**：原文為「Lactic acid（乳酸）是人體內源性代謝物，在香港有 7 張單一成分許可證，但本次整理的資料中未載明核准適應症。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證皆為複方；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-lactic_acid-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明 |
| 預測新適應症 | 非典型主動脈縮窄 (Atypical coarctation of aorta) |
| TxGNN 預測分數 | 0.9959 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 7 張／共 7 張） |
| 許可證數 | 7 張（有效 7 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Lactic Acid 作用機轉（非官方翻譯）：「pH降低劑」。英文原文："pH lowering agent"（[ChEMBL CHEMBL1200559 (lactic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200559)，CC BY-SA 3.0；查閱日期 2026-11-19）。乳酸是內源性代謝物，在香港以外用溶液、火棉膠（collodion）、血液透析與血液濾過溶液，以及複方乳酸鈉注射液等形式上市。

在已整理的資料中，找不到任何文獻或試驗把乳酸與主動脈縮窄連結起來。主動脈縮窄是結構性先天異常，通常以手術或介入治療處理，藥理上缺乏讓乳酸發揮作用的合理途徑。0.9959 的高分來自 TxGNN 模型（深度學習），可能反映模型在相關疾病之間學到的相似性，不是生物學證據。

其他排名前 10 的預測（如主動脈畸形、食道畸形、閉經、乾眼症、食道疾病、眼疾、馬尾症候群等）同樣沒有可信的治療機轉。部分文獻甚至顯示潛在的不利訊號，例如乳酸會上調巨噬細胞 VEGF 並促進脈絡膜新生血管，吲哚-3-乳酸則降低食道鱗狀細胞癌的抗 PD-1 療效。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

針對首位預測（非典型主動脈縮窄）目前無相關文獻。

為提供參考，以下列出排名第 2 的「主動脈畸形」中相關性最高的文獻。這些研究均與乳酸治療本身無直接關係：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [3367436](https://pubmed.ncbi.nlm.nih.gov/3367436/) | 1988 | 前臨床/動物 | Journal of Vascular Surgery | 兔子主動脈縮窄模型中，研究主動脈壁呼吸與糖解代謝和動脈粥樣硬化易感性的關係 |
| [25157439](https://pubmed.ncbi.nlm.nih.gov/25157439/) | 2015 | 前臨床/動物（器械） | Catheterization and Cardiovascular Interventions | 聚左旋乳酸（PLLA）可降解支架用於兔降主動脈，評估可行性與中期結果；PLLA 是材料而非乳酸藥物 |
| [32382764](https://pubmed.ncbi.nlm.nih.gov/32382764/) | 2020 | 病例系列 | Pediatric Cardiology | 以 PLLA 可吸收微板外部懸吊，處理先天性心臟病嬰兒的支氣管軟化 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-42195 | VERRUFILM SOLUTION | 複方 | LABORATOIRES BAILLEUL LIMITED | 有效 |
| HK-67340 | COLLOPAINT COLLODION | 複方 | WELL FAVOURED LTD | 有效 |
| HK-67554 | DUOCARE COLLODION | 複方 | WELL FAVOURED LTD | 有效 |
| HK-67322 | COLLOFILM COLLODION | 複方 | WELL FAVOURED LTD | 有效 |
| HK-12847 | DUOFILM LIQ | 複方 | STADA PHARMACEUTICALS (ASIA) LIMITED | 有效 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

另有 2 張許可證：HK-55926（複方乳酸鈉哈特曼氏注射液）與 HK-62237（PRISMASOL B0，血液濾過與血液透析溶液），含本藥成分的許可證皆為複方，張數與狀態見本頁快速總覽與許可證表。

<!-- review:begin hk-lic-20261124d-lactic_acid-1 -->

> **查核更正（2026-11-24）**：原文為「共 7 張，皆為有效的單一成分許可證。」。已更正：依衞生署藥物辦公室註冊名單的成分欄（activeIng，以「;」分隔），原句的單一成分／複方說法跟註冊名單不符（事實層原本以「;;」切成分，每張都算成單一成分；2026-11-24 起依本站成分欄切分）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124d-lactic_acid-1 -->

---

<!-- review:begin hk-lf-20261225-lactic_acid-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Lactic Acid 在資料中有 7 項註冊，其中 7 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | lactic acid; salicylic acid | 5 |
| 有效成分組合（註冊名單原文） | calcium chloride; lactic acid; potassium chloride; sodium chloride; sodium hydroxide | 1 |
| 有效成分組合（註冊名單原文） | calcium chloride; lactic acid; magnesium chloride; sodium bicarbonate; sodium chloride | 1 |
| 註冊證持有商 | WELL FAVOURED LTD | 3 |
| 註冊證持有商 | LABORATOIRES BAILLEUL LIMITED | 1 |
| 註冊證持有商 | STADA PHARMACEUTICALS (ASIA) LIMITED | 1 |
| 註冊證持有商 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 1 |
| 註冊證持有商 | VANTIVE HEALTHCARE LIMITED | 1 |
| 製劑類別 | 複方 | 7 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 7 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-lactic_acid-1 -->

## 安全性考量

- **藥物交互作用**：共查得 17 筆交互作用，無嚴重等級，以中度與輕度為主。
  - 中度：Doxycycline、Tetracycline、Minocycline、Demeclocycline、Oxytetracycline、Acetylsalicylic acid、Salicylic acid (sodium)、Ephedrine、Pseudoephedrine
  - 輕度：Chlorpropamide、Tolazamide、Glipizide、Glyburide、Acetohexamide、Tolbutamide、Methotrexate

其餘警語與禁忌症資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症皆停留在 L5，沒有臨床試驗，文獻也無法支持乳酸作為治療藥物。
- 首位預測是需手術或介入處理的結構性先天異常，缺乏藥理合理性。

**若要推進需要：**
- 釐清乳酸在香港各許可證下的核准適應症與劑型。
- 取得詳細的作用機轉資料，評估與任一預測適應症的機轉關聯。
- 取得原廠仿單的警語與禁忌症，完成安全性篩選。
- 若仍要探索，建議優先重新篩選機轉較合理的適應症（如與乳酸代謝或局部外用相關的皮膚、婦科方向），並先進行前臨床驗證。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1200559 (lactic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200559) |
| 2026-11-24 | 「Lactic acid（乳酸）是人體內源性代謝物，在香港有 7 張單一成分許可證」→「Lactic acid（乳酸）是人體內源性代謝物，在香港有含」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-11-24 | 「共 7 張，皆為有效的單一成分許可證。」→「含本藥成分的許可證皆為複方，張數與狀態見」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 7 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

