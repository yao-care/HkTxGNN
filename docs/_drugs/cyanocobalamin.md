---
layout: default
title: Cyanocobalamin
parent: 僅模型預測 (L5)
nav_order: 232
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "CYANOCOBALAMIN"
predicted_indications: ["biotin metabolic disease"]
description: "Cyanocobalamin：預測新適應症為生物素代謝疾病 (biotin metabolic disease)（證據等級 L5）。香港藥劑製品註冊：77 張（有效 76 張）"
---

# Cyanocobalamin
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

## Cyanocobalamin: 生物素代謝疾病 (biotin metabolic disease)
{: .text-alpha }

## 一句話總結

Cyanocobalamin（氰鈷胺，維生素 B12）原本用於治療維生素 B12 缺乏症與各類貧血（如惡性貧血）。
TxGNN 模型預測它可能對**生物素代謝疾病 (Biotin Metabolic Disease)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇**關聯性很低的文獻（一般性綜述），屬於僅有模型預測的階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 生物素代謝疾病 (biotin metabolic disease) |
| TxGNN 預測分數 | 0.9960 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 76 張／共 77 張） |
| 許可證數 | 77 張（有效 76 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Cyanocobalamin 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「臨床藥理學 維生素 B12 對生長、細胞增殖、造血作用，以及核蛋白與髓鞘的合成至關重要。」英文原文："CLINICAL PHAMRACOLOGY Vitamin B12 is essential to growth, cell reproduction, hematopoiesis, and nucleoprotein and myelin synthesis."（[DailyMed: cyanocobalamin prescribing information, SOLA Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e559c6c8-2973-77fb-e053-2995a90af43d)，版本日期 2025-12-08；查閱日期 2026-11-19）。Cyanocobalamin 是維生素 B12 的人工合成形式，在體內轉化為活性輔酶，其在 B12 缺乏症與相關貧血中的療效已被廣泛確立。

生物素與鈷胺素同屬 B 群維生素，都是代謝酶的輔因子。例如，丙醯輔酶 A 羧化酶依賴生物素，甲基丙二醯輔酶 A 變位酶依賴鈷胺素，兩者都參與丙酸代謝路徑。這可能是模型給出高分的原因之一。

不過，這**僅是未經驗證的假設**。現有資料並未顯示 cyanocobalamin 能治療生物素代謝疾病（如生物素酶缺乏症或全羧化酶合成酶缺乏症）。這類疾病的標準治療是補充生物素。高預測分數（0.9960）來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，並非生物學證據，不等於臨床有效。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [1368195](https://pubmed.ncbi.nlm.nih.gov/1368195/) | 1992 | Review | Journal of Chemical Technology and Biotechnology | 綜述以生物技術方法（發酵、生物轉化）生產維生素、輔酶及相關生化物質；內容為製造工藝，並未探討 cyanocobalamin 在生物素代謝疾病的臨床使用 |

---

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，下表列出 5 張主要許可證。資料中未收錄核准適應症文字與劑型。

<!-- review:begin hk-lic-20261117-cyanocobalamin-1 -->

> **查核更正（2026-11-24）**：原文為「本藥在香港有 20 張有效單一成分許可證，」。已更正：HK-48375 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-cyanocobalamin-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-63076 | VIDALIC B12 SOLUTION FOR INJECTION 2000MCG/ML | 單一成分 | DELTAPHARM LIMITED | 有效 |
| HK-12579 | BITAMIN INJ 1000MCG/ML | 單一成分 | MOUNTAIN TRADING CO LTD | 有效 |
| HK-56543 | VITAMIN B12 INJ 1000MCG/ML | 單一成分 | DELTAPHARM LIMITED | 有效 |
| HK-26263 | NEO-ACTIVE VITAMIN B12 TAB 100MCG | 單一成分 | CHRISTO PHARM LTD | 有效 |
| HK-46964 | COBAMIN OPHTHALMIC SOLUTION 0.02% | 單一成分 | SANTEN PHARMACEUTICAL (HONG KONG) LIMITED | 有效 |

上表列出其中 5 張（共 77 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-cyanocobalamin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Cyanocobalamin 在資料中有 77 項註冊，其中 76 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | cyanocobalamin; indomethacin; magnesium trisilicate; pyridoxine hydrochloride; thiamine hydrochloride | 26 |
| 有效成分組合（註冊名單原文） | cyanocobalamin | 14 |
| 有效成分組合（註冊名單原文） | cyanocobalamin; dipotassium glycyrrhizate; naphazoline hydrochloride; pyridoxine hydrochloride | 6 |
| 有效成分組合（註冊名單原文） | cyanocobalamin; pyridoxine hydrochloride; thiamine hydrochloride | 4 |
| 有效成分組合（註冊名單原文） | cyanocobalamin; cyproheptadine hydrochloride; nicotinamide; pyridoxine (as hydrochloride); riboflavin; thiamine (as nitrate) | 4 |
| 有效成分組合（註冊名單原文） | calcium pantothenate; cyanocobalamin; nicotinamide; pyridoxine hydrochloride; riboflavin; silymarin; thiamine hydrochloride | 3 |
| 有效成分組合（註冊名單原文） | 其餘 17 項 | 19 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 27 |
| 註冊證持有商 | SATO PHARMACEUTICAL (HK) CO LTD | 7 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 4 |
| 註冊證持有商 | DELTAPHARM LIMITED | 3 |
| 註冊證持有商 | MOUNTAIN TRADING CO LTD | 3 |
| 註冊證持有商 | 其餘 24 項 | 32 |
| 製劑類別 | 複方 | 62 |
| 製劑類別 | 單一成分 | 14 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 76 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-cyanocobalamin-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共查得 100 筆交互作用，以下為部分列出的項目，嚴重度皆為輕微或未知：
  - 輕微 (Minor)：組織胺 H2 受體拮抗劑（famotidine、ranitidine、cimetidine、nizatidine）、質子幫浦抑制劑（omeprazole、esomeprazole、lansoprazole、dexlansoprazole、pantoprazole、rabeprazole）、氯化鉀
  - 嚴重度未知 (Unknown)：metformin、glimepiride、acarbose、rosiglitazone、mesalazine、doxycycline、morphine、sucralfate

  制酸類藥物與 metformin 可能降低 B12 吸收，長期併用時宜留意。

其他警語與禁忌症資料請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高（0.9960），但目前沒有任何臨床試驗，唯一的文獻為與臨床無關的製造工藝綜述，機轉連結也未獲資料支持。
- 生物素代謝疾病已有明確的標準治療（補充生物素），沒有證據顯示 cyanocobalamin 能提供額外益處。

**若要推進需要：**
- 補齊作用機轉資料，並以文獻檢索驗證 B12 與生物素代謝疾病（如生物素酶缺乏症、全羧化酶合成酶缺乏症）之間是否有實際關聯
- 搜尋是否有病例報告或前臨床研究支持此用途
- 取得香港衛生署核准的仿單，確認警語與禁忌症，完成安全性篩選
- 若前述證據支持，再考慮設計小規模探索性研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「本藥在香港有 20 張有效單一成分許可證，」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: cyanocobalamin prescribing information, SOLA Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e559c6c8-2973-77fb-e053-2995a90af43d) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 76 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

