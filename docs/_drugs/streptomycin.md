---
layout: default
title: Streptomycin
parent: 僅模型預測 (L5)
nav_order: 835
evidence_level: L5
indication_count: 10
monitor_inn: "STREPTOMYCIN"
predicted_indications: ["conjunctivitis", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "otitis externa", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "Lyme disease", "infectious otitis interna"]
last_modified_at: 2026-11-24
description: "Streptomycin：預測新適應症為結膜炎 (Conjunctivitis)（證據等級 L5）。原適應症：知識圖譜中記錄的關聯包括肺結核、兔熱病、鼠疫、布氏桿菌病等"
---

# Streptomycin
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

## Streptomycin：從結核病等細菌感染到結膜炎
{: .text-alpha }

## 一句話總結

Streptomycin（鏈黴素）是一種胺基糖苷類抗生素，知識圖譜中記錄的用途包括肺結核、鼠疫、兔熱病、布氏桿菌病等細菌感染。
TxGNN 模型預測它可能對**結膜炎 (Conjunctivitis)** 有效，但目前**沒有臨床試驗**，僅有數篇間接相關的文獻（多為個案報告、舊文獻或感受性研究），沒有直接研究其治療結膜炎療效的證據。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜中記錄的關聯包括肺結核、兔熱病、鼠疫、布氏桿菌病等（香港許可證未載明核准適應症文字） |
| 預測新適應症 | 結膜炎 (Conjunctivitis) |
| TxGNN 預測分數 | 0.9987 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Streptomycin 作用機轉（非官方翻譯）：「細菌 70S 核糖體抑制劑」。英文原文："Bacterial 70S ribosome inhibitor"（[ChEMBL CHEMBL3184791 (streptomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3184791)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，Streptomycin 屬於殺菌性胺基糖苷類抗生素，一般認為其作用是抑制細菌 30S 核糖體次單位，進而阻斷蛋白質合成。

結膜炎若由細菌引起，理論上可能涵蓋 Streptomycin 具活性的病原體。例如，由土倫法蘭西斯菌（兔熱病）引起的眼腺型症候群（Parinaud 症候群），以及布氏桿菌角膜結膜炎，均有個案報告。不過，這種關聯是透過病原體譜間接建立的，所提供的文獻並不支持以局部眼用方式使用 Streptomycin。

需特別說明：所列文獻多數是個案報告、病原體感受性調查、動物研究或基礎研究，並未直接評估 Streptomycin 對結膜炎的療效，因此證據等級只能判定為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下為與結膜炎較相關的文獻，皆為間接證據：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38298538](https://pubmed.ncbi.nlm.nih.gov/38298538/) | 2023 | Review | Frontiers in Microbiology | 回顧兔熱病的實驗與臨床治療資料；局部感染可表現為結膜炎 |
| [38941282](https://pubmed.ncbi.nlm.nih.gov/38941282/) | 2024 | 個案報告 | American Journal of Case Reports | 土倫法蘭西斯菌感染造成 Parinaud 眼腺症候群（肉芽腫性結膜炎） |
| [6789462](https://pubmed.ncbi.nlm.nih.gov/6789462/) | 1981 | 個案報告 | South African Medical Journal | 布氏桿菌疫苗濺入眼睛導致角膜結膜炎；全身性使用四環素、複方新諾明與 Streptomycin 並合併局部治療 |
| [3317953](https://pubmed.ncbi.nlm.nih.gov/3317953/) | 1987 | Review | Survey of Ophthalmology | 回顧眼科使用 Tobramycin，內容僅提及 Streptomycin 為首個胺基糖苷類抗生素 |
| [19584516](https://pubmed.ncbi.nlm.nih.gov/19584516/) | 2009 | 個案報告 | Indian Journal of Medical Microbiology | 家族性兔熱病個案報告 |
| [21484175](https://pubmed.ncbi.nlm.nih.gov/21484175/) | 2011 | 世代研究 | J Ophthalmic Inflamm Infect | 奈及利亞拉哥斯結膜炎致病菌與抗生素抗藥性調查 |
| [22639311](https://pubmed.ncbi.nlm.nih.gov/22639311/) | 2012 | 世代研究 | Mikrobiyoloji Bulteni | 土耳其 Konya 地區 35 例兔熱病的臨床與實驗室特徵 |
| [15442493](https://pubmed.ncbi.nlm.nih.gov/15442493/) | 1950 | 文獻（舊） | La Semana Médica | 原發性結核性結膜炎合併頜下淋巴結瘻管，使用全身與局部 Streptomycin 治療 |
| [13075256](https://pubmed.ncbi.nlm.nih.gov/13075256/) | 1953 | 文獻（舊） | Revue Internationale du Trachome | 摩洛哥季節性結膜炎以 Streptomycin 與氯胺點眼的預防與治療比較 |
| [1990140](https://pubmed.ncbi.nlm.nih.gov/1990140/) | 1991 | 世代研究 | J Med Microbiol | 奈及利亞金黃色葡萄球菌臨床分離株特徵，含 Streptomycin 抗藥性 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-62354 | STREPTOMYCIN SULPHATE REIG JOFRE POWDER FOR SOLUTION FOR INJECTION 1G | 單一成分 | HIND WING CO LTD | 有效 |
| HK-11269 | NEODIARISTIN POWDER (VET) | 複方 | WAI LUNG HONG AGRIBUSINESS LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-streptomycin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Streptomycin 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | streptomycin (as sulfate) | 1 |
| 有效成分組合（註冊名單原文） | neomycin (as sulfate); nicotinamide; phthalylsulfathiazole; riboflavin; streptomycin (as sulfate); sulfaguanidine | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | WAI LUNG HONG AGRIBUSINESS LTD | 1 |
| 製劑類別 | 單一成分 | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-streptomycin-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯**（非仿單文字）：腎臟疾病、膿輸尿管、高鈣血症、腎鈣質沉著症、磷代謝疾病、中樞神經源性眩暈、重症肌無力（含成人型）、神經肌肉接合部疾病、帕金森氏症候群及帕金森氏症。
- **藥物交互作用**：共查得 100 筆，以下列出主要者。
  - 嚴重 (Major)：Botulinum toxin type A、人類免疫球蛋白 G（靜脈注射）、Bacitracin。
  - 中度 (Moderate)：Amikacin、Amphotericin B（含脂質複合物）、Neomycin（局部）、Ketorolac、Ibuprofen、Celecoxib、阿斯匹靈等，其中多為腎毒性或耳毒性疊加相關的組合。
  - 輕微 (Minor)：Lidocaine。
- 相關的 Streptomycin 耳毒性線索：本次資料中有一筆文獻描述 Streptomycin 引起的迷路炎，提示前庭與耳蝸毒性風險。

完整警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何直接研究 Streptomycin 治療結膜炎的臨床試驗或文獻，現有資料只是透過病原體譜的間接推論，證據等級為 L5。
- 局部眼用使用未獲文獻支持，且已有其他眼用抗生素可選；全身性使用則需考量腎毒性與耳毒性。

**若要推進需要：**
- 確認結膜炎的致病菌（如兔熱病、布氏桿菌、結核等特定病原）中，Streptomycin 具有明確療效的亞型。
- 取得作用機轉與香港許可證核准適應症文字。
- 取得原廠仿單的警語與禁忌資訊。
- 評估給藥途徑（全身性與局部）及其安全性，並與現有眼用抗生素進行比較。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL3184791 (streptomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3184791) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

