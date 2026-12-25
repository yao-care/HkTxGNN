---
layout: default
title: Nitrofurantoin
parent: 僅模型預測 (L5)
nav_order: 624
evidence_level: L5
indication_count: 10
monitor_inn: "NITROFURANTOIN"
predicted_indications: ["rheumatoid arthritis", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies", "diabetic nephropathy", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "sclerosing cholangitis", "methemoglobinemia, alpha type", "gout", "methemoglobinemia"]
last_modified_at: 2026-11-24
description: "Nitrofurantoin：預測新適應症為類風濕性關節炎 (Rheumatoid Arthritis)（證據等級 L5）。原適應症：本次整理的資料中，香港許可證未載明核准適應症文字"
---

# Nitrofurantoin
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

## Nitrofurantoin：從泌尿道感染到類風濕性關節炎（預測，不建議推進）
{: .text-alpha }

## 一句話總結

Nitrofurantoin 是一種泌尿道抗菌藥，在香港有含本藥成分的許可證（包括單一成分與複方製劑；張數見本頁快速總覽與「香港上市資訊」的許可證表）。
TxGNN 模型預測它可能對**類風濕性關節炎 (Rheumatoid Arthritis)** 有效。
但目前**沒有任何臨床試驗**，文獻也只呈現藥物傷害（如肺纖維化）或間接關聯，缺乏療效證據，因此建議暫緩（Hold）。

<!-- review:begin hk-lic-20261124b-nitrofurantoin-1 -->

> **查核更正（2026-11-24）**：原文為「Nitrofurantoin 是一種泌尿道抗菌藥，在香港有 5 張單一成分許可證。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證包括單一成分與複方製劑；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-nitrofurantoin-1 -->

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本次整理的資料中，香港許可證未載明核准適應症文字 |
| 預測新適應症 | 類風濕性關節炎 (Rheumatoid Arthritis) |
| TxGNN 預測分數 | 0.9989 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Nitrofurantoin 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Nitrofurantoin 是一種抗菌藥物。[…] Nitrofurantoin 可被多種酶（包括細菌黃素蛋白）還原為具反應性的中間產物，這些中間產物會損害 DNA 及蛋白質等巨分子。」英文原文："Nitrofurantoin is an antibacterial drug. […] Nitrofurantoin is reduced by a wide range of enzymes including bacterial flavoproteins to reactive intermediates which are damaging to macromolecules such as DNA and proteins."（[DailyMed: nitrofurantoin prescribing information, Somerset Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd99ba40-edff-47c3-9ee4-7e5b7774e5b5)，版本日期 2026-01-22；查閱日期 2026-11-19）。Nitrofurantoin 是泌尿道抗菌藥，沒有已知機轉可連結到類風濕性關節炎的發病過程（自體免疫性關節發炎）。

相反地，相關文獻多描述負面關聯：
- 藥物引起的肺纖維化（nitrofurantoin 為已知誘發藥物，類風濕性關節炎患者本身也易有肺部病變）。
- 一例同時使用 methotrexate 與 nitrofurantoin 的類風濕性關節炎患者，發生不可逆的肺纖維化。
- 一項世代研究探討抗生素使用與類風濕性關節炎發作的關聯。

因此，0.999 的高分較可能反映「兩者共同出現在肺毒性相關文獻」這類關聯，而非治療訊號。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下文獻均未直接證明 nitrofurantoin 對類風濕性關節炎有治療效果。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31222078](https://pubmed.ncbi.nlm.nih.gov/31222078/) | 2019 | 世代研究 | Scientific Reports | 以自身對照病例系列分析抗生素使用與類風濕性關節炎發作的關聯 |
| [3335140](https://pubmed.ncbi.nlm.nih.gov/3335140/) | 1988 | 世代研究 | Chest | 因間質性肺纖維化住院的類風濕性關節炎患者預後不佳 |
| [15195196](https://pubmed.ncbi.nlm.nih.gov/15195196/) | 2004 | Review | Saudi Medical Journal | 藥物（含 nitrofurantoin）可引起肺纖維化；類風濕性關節炎也是易感疾病 |
| [25362778](https://pubmed.ncbi.nlm.nih.gov/25362778/) | 2014 | Review | La Revue du Praticien | 藥物性間質性肺病的整理，nitrofurantoin 列為相關抗生素 |
| [35145797](https://pubmed.ncbi.nlm.nih.gov/35145797/) | 2022 | 病例報告 | Cureus | 94 歲女性併用 methotrexate 與 nitrofurantoin，造成不可逆肺纖維化 |
| [41635325](https://pubmed.ncbi.nlm.nih.gov/41635325/) | 2026 | 病例報告 | Cureus | 自體免疫肝炎與藥物性肝損傷的鑑別，nitrofurantoin 為需排除的藥物之一 |
| [11937933](https://pubmed.ncbi.nlm.nih.gov/11937933/) | 2002 | 病例報告 | Annales de Dermatologie et de Vénéréologie | phenylbutazone 引起唾液腺炎，提及 nitrofurantoin 亦有類似報告 |
| [8104358](https://pubmed.ncbi.nlm.nih.gov/8104358/) | 1993 | 病例報告 | Revue de Pneumologie Clinique | 金鹽引起的肺炎與 CD4 肺泡炎 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-05065 | NITROFURANTOIN TAB 50MG (SYNCO) | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |
| HK-43743 | APO-NITROFURANTOIN TAB 100MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-50570 | UROBID CAP | 複方 | EUROPHARM LAB CO LTD | 有效 |
| HK-43231 | UROBILIN CAP | 複方 | EUROPHARM LAB CO LTD | 有效 |
| HK-50571 | UROSINA CAP | 複方 | EUROPHARM LAB CO LTD | 有效 |

<!-- licenses:end -->

含本藥成分的許可證包括單一成分與複方製劑（張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表）。

<!-- review:begin hk-lic-20261124b-nitrofurantoin-2 -->

> **查核更正（2026-11-24）**：原文為「5 張許可證均為單一成分且有效。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證包括單一成分與複方製劑；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-nitrofurantoin-2 -->

<!-- review:begin hk-lf-20261225-nitrofurantoin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Nitrofurantoin 在資料中有 5 項註冊，其中 5 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | nitrofurantoin; phenazopyridine hydrochloride | 3 |
| 有效成分組合（註冊名單原文） | nitrofurantoin | 2 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 3 |
| 註冊證持有商 | SYNCO (H.K.) LIMITED | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 製劑類別 | 複方 | 3 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 5 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-nitrofurantoin-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯**（非仿單文字）：糖尿病、糖尿病酮酸中毒、無尿、周邊神經病變、間質性肺病、困難梭狀芽孢桿菌結腸炎、腎功能不全、G6PD 缺乏症、藥物性肝損傷、阻塞性黃疸、肝炎、維生素 B12 缺乏、視神經炎、肺纖維化等。
- **藥物交互作用**（共查得 100 筆，以下為部分）：
  - 中度：Metronidazole、Balsalazide、Picosulfuric acid、Naltrexone、Rosuvastatin、Simvastatin。
  - 輕度：Atropine、Hyoscyamine、Glycopyrronium、Dicyclomine，以及含鎂制酸劑（氫氧化鎂、氧化鎂等）。
- **預測相關的安全訊號**：文獻顯示 nitrofurantoin 可引起肺纖維化、肝損傷，以及在 G6PD 缺乏者出現溶血性貧血與高鐵血紅素血症。類風濕性關節炎患者常併用 methotrexate，併用時有肺毒性風險。

仿單的警語與禁忌資料尚未取得，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何針對類風濕性關節炎的臨床試驗或直接研究，證據等級為 L5。
- 文獻反映的是潛在傷害（肺毒性、肝毒性），而非療效。

**若要推進需要：**
- 取得作用機轉資料，並說明其與類風濕性關節炎發病機制的關聯。
- 取得香港仿單的核准適應症、警語與禁忌。
- 有前臨床或臨床研究直接證明對類風濕性關節炎的療效。
- 評估與 methotrexate 併用的肺毒性風險。

**其他預測的補充：**
其餘預測（如糖尿病腎病變、硬化性膽管炎、痛風、高鐵血紅素血症等）同樣缺乏療效證據，部分文獻反映的是不良反應。以高鐵血紅素血症為例，文獻顯示 nitrofurantoin 會誘發該病況，屬安全風險而非治療訊號，不應視為再利用的支持。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: nitrofurantoin prescribing information, Somerset Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd99ba40-edff-47c3-9ee4-7e5b7774e5b5) |
| 2026-11-24 | 「Nitrofurantoin 是一種泌尿道抗菌藥，在香港有 5 張單一成分許可證」→「Nitrofurantoin 是一種泌尿道抗菌藥，在香港有含」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-11-24 | 「5 張許可證均為單一成分且有效。」→「含本藥成分的許可證包括單一成分與複方製劑（張數與有效張數見本」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 5 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

