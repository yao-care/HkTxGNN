---
layout: default
title: Arginine
parent: 中證據等級 (L3-L4)
nav_order: 70
drugbank_id: DB00125
evidence_level: L4
indication_count: 1
last_modified_at: 2026-12-01
description: "Arginine：預測新適應症為胃輕癱 (Gastroparesis)（證據等級 L4）。原適應症：香港許可證資料未載明核准適應症"
monitor_inn: "ARGININE"
predicted_indications: ["gastroparesis (disease)"]
---

# Arginine
{: .fs-9 }

證據等級: **L4** | 預測適應症: **1** 個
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

## Arginine：從營養支持（原適應症資料缺失）到胃輕癱 (Gastroparesis)
{: .text-alpha }

## 一句話總結

Arginine（精胺酸）是一種胺基酸，在香港以多種靜脈輸注胺基酸製劑上市。
TxGNN 模型預測它可能對**胃輕癱 (Gastroparesis)** 有效，
但目前**沒有臨床試驗**，僅有 **9 篇文獻**（皆為動物研究、機轉研究或個案報告），證據仍屬前臨床階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未載明核准適應症 |
| 預測新適應症 | 胃輕癱 (Gastroparesis) |
| TxGNN 預測分數 | 0.9942 |
| 證據等級 | L4 |
| 香港上市 | 上市中（有效許可證 36 張／共 36 張） |
| 許可證數 | 36 張（有效 36 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Arginine 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「靜脈輸注 R-Gene ® 10 常會使腦下垂體功能正常之受試者的血漿人類生長激素 (HGH) 濃度顯著上升。此功能受損的病人，這種上升通常會減弱或不出現。」英文原文："Intravenous infusion of R-Gene ® 10 often induces a pronounced rise in the plasma level of human growth hormone (HGH) in subjects with intact pituitary function. This rise is usually diminished or absent in patients with impairment of this function."（[DailyMed: R-Gene (arginine hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6accf33f-9841-4327-8923-93c42020ef12)，版本日期 2024-04-02；查閱日期 2026-12-01）。不過從已知的生理機制來看，精胺酸是一氧化氮合成酶（nNOS）的受質。腸道神經系統中的氮能神經元（nitrergic neurons）利用它產生一氧化氮（NO），而 NO 介導的胃底與幽門括約肌鬆弛，對胃的容受性與排空相當重要。

前臨床研究提供了間接支持：小鼠實驗顯示，糖皮質素誘發的胃輕癱與 L-精胺酸耗竭有關（PMID 25057793），這暗示補充精胺酸可能恢復 NO 訊號與胃動力。另外，帕金森氏症大鼠模型的幽門氮能鬆弛受損（PMID 35380456），以及糖尿病 BB 大鼠的肌間神經病變（PMID 18312542），都與氮能功能不足的概念一致。

但必須強調，這些證據大多是間接的，且幾乎全為囓齒類動物研究。目前沒有登記中的人體試驗，高分的 TxGNN 預測只是計算推論。其餘數篇文獻談的是胃電刺激、薦神經刺激、高血糖、ghrelin 或過敏反應，並未測試精胺酸作為治療。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [25057793](https://pubmed.ncbi.nlm.nih.gov/25057793/) | 2014 | 動物研究（小鼠） | Endocrinology | 糖皮質素經由耗竭 L-精胺酸誘發胃輕癱 |
| [35380456](https://pubmed.ncbi.nlm.nih.gov/35380456/) | 2022 | 動物研究（大鼠）、機轉 | Am J Physiol Gastrointest Liver Physiol | 帕金森氏症大鼠模型的幽門氮能鬆弛功能受損 |
| [18312542](https://pubmed.ncbi.nlm.nih.gov/18312542/) | 2008 | 動物研究（大鼠）、機轉 | Neurogastroenterol Motil | 糖尿病 BB 大鼠空腸肌間神經病變與 nNOS 表現 |
| [18322959](https://pubmed.ncbi.nlm.nih.gov/18322959/) | 2008 | 動物研究（小鼠） | World J Gastroenterol | Ghrelin 與 GHRP-6 對糖尿病胃輕癱小鼠胃動力的影響 |
| [21193530](https://pubmed.ncbi.nlm.nih.gov/21193530/) | 2011 | 動物研究 | Am J Physiol Gastrointest Liver Physiol | 高血糖經由結狀神經節 KATP 通道抑制胃動力 |
| [19023028](https://pubmed.ncbi.nlm.nih.gov/19023028/) | 2009 | 動物研究（犬） | Am J Physiol Gastrointest Liver Physiol | 同步胃電刺激經氮能路徑改善迷走神經切除後的胃容受性 |
| [31984783](https://pubmed.ncbi.nlm.nih.gov/31984783/) | 2020 | 動物研究（大鼠） | Am J Physiol Gastrointest Liver Physiol | 薦神經刺激增加大鼠胃容受性 |
| [8194696](https://pubmed.ncbi.nlm.nih.gov/8194696/) | 1994 | 動物研究（大鼠） | Gastroenterology | 食物蛋白過敏反應引起的胃運動反應 |
| [33867519](https://pubmed.ncbi.nlm.nih.gov/33867519/) | 2021 | 個案報告 | Am J Case Rep | m.3243A>G 帶原者經生活型態調整後血清乳酸恢復正常（與精胺酸治療胃輕癱關聯有限） |

---

## 香港上市資訊

香港含本藥成分的許可證皆為複方，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出部分主要許可證。資料中未載明劑型與核准適應症。

<!-- review:begin hk-lic-20261117-arginine-1 -->

> **查核更正（2026-11-24）**：原文為「本藥在香港共有 20 張有效許可證（皆為單一成分），以下列出 5 張主要許可證。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為複方，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-arginine-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66931 | LYSAKARE SOLUTION FOR INFUSION 25G/25G | 複方 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-57540 | AMINOL-S INJ | 複方 | WINGS PHARMACEUTICAL LTD | 有效 |
| HK-62100 | AMINOGEN-S SOLUTION FOR INFUSION | 複方 | WINGS PHARMACEUTICAL LTD | 有效 |
| HK-58914 | PAN-AMIN G INJ | 複方 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 有效 |
| HK-67075 | AMINOVEN INFANT SOLUTION FOR INFUSION 10% W/V | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 36 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-arginine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Arginine 在資料中有 36 項註冊，其中 36 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | arginine hydrochloride; glycine; histidine hydrochloride; isoleucine; leucine; lysine hydrochloride; methionine; phenylalanine; sorbitol; threonine; tryptophan; valine | 4 |
| 有效成分組合（註冊名單原文） | alanine; arginine; calcium chloride; fish oil; glucose; glycine; histidine; isoleucine; leucine; lysine (as acetate); magnesium sulfate; methionine; olive oil, refined; phenylalanine; potassium chloride; proline; serine; sodium acetate; sodium glycerophosphate; soya oil; taurine; threonine; triglycerides medium-chain; tryptophan; tyrosine; valine; zinc sulfate | 3 |
| 有效成分組合（註冊名單原文） | alanine; arginine; aspartic acid; calcium chloride dihydrate; glucose (as monohydrate); glutamic acid; glycine; histidine (as hydrochloride); isoleucine; leucine; lysine (as hydrochloride); magnesium acetate tetrahydrate; methionine; omega-3-acid triglycerides; phenylalanine; potassium acetate; proline; serine; sodium acetate trihydrate; sodium chloride; sodium dihydrogen phosphate dihydrate; sodium hydroxide; soya oil; threonine; triglycerides medium-chain; tryptophan; valine; zinc acetate dihydrate | 3 |
| 有效成分組合（註冊名單原文） | arginine hydrochloride; glycine; histidine hydrochloride dihydrate; isoleucine; leucine; lysine hydrochloride dihydrate; methionine; phenylalanine; sorbitol; threonine; tryptophan; valine | 2 |
| 有效成分組合（註冊名單原文） | alanine; arginine hydrochloride; cysteine hydrochloride monohydrate; glycine; histidine hydrochloride monohydrate; isoleucine; leucine; lysine hydrochloride; methionine; phenylalanine; proline; serine; threonine; tryptophan; valine | 2 |
| 有效成分組合（註冊名單原文） | alanine; arginine; aspartic acid; calcium chloride dihydrate; glucose (as monohydrate); glutamic acid; glycine; histidine; isoleucine; leucine; lysine (as acetate); magnesium chloride hexahydrate; methionine; olive oil, refined; phenylalanine; potassium chloride; proline; serine; sodium acetate trihydrate; sodium glycerophosphate; soya oil; threonine; tryptophan; tyrosine; valine | 2 |
| 有效成分組合（註冊名單原文） | 其餘 19 項 | 20 |
| 註冊證持有商 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 8 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 8 |
| 註冊證持有商 | B. BRAUN MEDICAL (HK) LTD | 6 |
| 註冊證持有商 | BAXTER HEALTHCARE LIMITED | 6 |
| 註冊證持有商 | FALKAN MEDICAL LIMITED | 4 |
| 註冊證持有商 | 其餘 3 項 | 4 |
| 製劑類別 | 複方 | 36 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 36 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-arginine-1 -->

## 安全性考量

- **知識圖譜標示的潛在禁忌疾病**（來自 TxGNN 知識圖譜的藥物-疾病關聯，並非仿單內容）：
  - 腎臟相關：腎臟病、慢性腎臟病、慢性腎衰竭、末期腎衰竭、腎結石、腎鈣質沉著症、急性尿酸腎病變、腎小管酸中毒
  - 代謝相關：代謝性酸中毒、酸中毒、高鈣血症、惡性腫瘤體液性高鈣血症、副甲狀腺功能亢進、纖維性骨炎、磷代謝疾病、苯丙酮尿症與苯丙胺酸代謝異常
  - 心血管相關：心臟病、心血管疾病、心室纖維顫動、毛地黃中毒
  - 血液相關：鐮狀細胞貧血、胎兒血紅素持續存在症
  - 其他：類肉瘤病、便秘、溶骨性轉移骨病灶、膿輸尿管

其他安全性資訊（警語、禁忌症、藥物交互作用）請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 證據等級為 L4，僅有囓齒類動物與機轉研究，沒有任何人體試驗，且 TxGNN 高分屬計算預測。
- 香港許可證缺乏適應症與仿單安全性資料，無法進行安全性篩選。

**若要推進需要：**
- 取得香港衛生署仿單，補齊核准適應症、警語與禁忌症
- 查詢 DrugBank 取得作用機轉（MOA）資料
- 設計並執行精胺酸用於胃輕癱的概念驗證研究（先釐清 NO 訊號缺失的病人族群）
- 評估給藥途徑可行性：目前香港製劑多為靜脈輸注，而胃輕癱較可能需要口服製劑
- 針對腎功能不全、代謝性酸中毒、心血管疾病等風險族群，制定排除與監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「本藥在香港共有 20 張有效許可證（皆為單一成分），以下列出 5 張主要許可證。」→「香港含本藥成分的許可證皆為複方，張數與有效張數見」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: R-Gene (arginine hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6accf33f-9841-4327-8923-93c42020ef12) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 36 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

