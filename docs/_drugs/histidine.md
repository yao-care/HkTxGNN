---
layout: default
title: Histidine
parent: 僅模型預測 (L5)
nav_order: 438
drugbank_id: DB00117
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Histidine：預測新適應症為胃輕癱 (Gastroparesis)（證據等級 L5）。原適應症：資料中未載明核准適應症"
monitor_inn: "HISTIDINE"
predicted_indications: ["gastroparesis (disease)", "sclerosing cholangitis"]
---

# Histidine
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

## Histidine：從營養補充（胺基酸輸液成分）到胃輕癱
{: .text-alpha }

## 一句話總結

Histidine（組胺酸）是人體必需胺基酸，在香港主要作為胺基酸輸液與靜脈營養製劑的成分使用。
TxGNN 模型預測它可能對**胃輕癱 (Gastroparesis)** 有效，但目前**沒有任何臨床試驗**，僅有 **1 篇**間接相關的文獻，且該文獻並不支持此預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料中未載明核准適應症（許可證多為胺基酸輸液／靜脈營養製劑） |
| 預測新適應症 | 胃輕癱 (Gastroparesis) |
| TxGNN 預測分數 | 0.9955 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 33 張／共 33 張） |
| 許可證數 | 33 張（有效 33 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。根據已知資訊，Histidine 是胺基酸輸液與靜脈營養複方的成分之一，主要功能是提供蛋白質合成所需的必需胺基酸。

在胃輕癱方面，唯一檢索到的文獻（PMID 42668409）探討的是 ATTRv 類澱粉變性症中的胃部類澱粉病變與黏膜去神經支配，屬於疾病病理的背景研究，並未評估 Histidine 或任何組胺酸相關路徑作為治療手段。因此，**目前資料無法支持 Histidine 與胃動力之間存在合理的機轉關聯**。

TxGNN 分數雖高（0.9955），但這只是模型預測，不等同於臨床證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [42668409](https://pubmed.ncbi.nlm.nih.gov/42668409/) | 2026 | 混合研究（病人、小鼠、病理） | Amyloid | 描述 ATTRv 類澱粉變性症的胃部類澱粉病變與黏膜去神經支配；未評估 Histidine，屬非支持性背景資料 |

---

## 其他值得注意的預測：硬化性膽管炎

TxGNN 對**硬化性膽管炎 (Sclerosing Cholangitis)** 的預測分數為 0.9927，證據等級 L4，僅有前臨床與間接研究，無臨床試驗：

- Histidine 是組胺的前驅物（經 L-組胺酸脫羧酶 HDC 轉換）。
- 小鼠研究顯示，肥大細胞分泌的組胺會增加膽管增生與纖維化（PMID 27351144、35799467）。
- 缺乏 HDC 的小鼠膽管損傷與肝纖維化減輕（PMID 32054995）。
- 阻斷 H1/H2 組胺受體可減輕 Mdr2-/- 小鼠的損傷與纖維化（PMID 29601088）。

這些證據顯示組胺訊號過度活化對疾病有害，補充 Histidine 作為組胺前驅物，**理論上可能加重而非改善疾病**，作用方向不確定，甚至可能相反。其餘文獻多為生物標記、遺傳學或肝移植後膽管病變，並未測試 Histidine 的治療效果。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-32089 | KETOSTERIL TAB | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-57540 | AMINOL-S INJ | 複方 | WINGS PHARMACEUTICAL LTD | 有效 |
| HK-58914 | PAN-AMIN G INJ | 複方 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 有效 |
| HK-59756 | CELAMIN G INJ | 複方 | FALKAN MEDICAL LIMITED | 有效 |
| HK-06059 | PAN-AMIN G INJ | 複方 | LUEN CHEONG HONG LTD | 有效 |

上表列出其中 5 張（共 33 張）。

<!-- licenses:end -->

香港含本藥成分的許可證皆為複方，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，此處僅列出其中部分。

<!-- review:begin hk-lic-20261117-histidine-1 -->

> **查核更正（2026-11-24）**：原文為「共 20 張有效單一成分許可證，此處僅列出前 5 張。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為複方，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-histidine-1 -->

---

<!-- review:begin hk-lf-20261225-histidine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Histidine 在資料中有 33 項註冊，其中 33 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | arginine hydrochloride; glycine; histidine hydrochloride; isoleucine; leucine; lysine hydrochloride; methionine; phenylalanine; sorbitol; threonine; tryptophan; valine | 4 |
| 有效成分組合（註冊名單原文） | alanine; arginine; calcium chloride; fish oil; glucose; glycine; histidine; isoleucine; leucine; lysine (as acetate); magnesium sulfate; methionine; olive oil, refined; phenylalanine; potassium chloride; proline; serine; sodium acetate; sodium glycerophosphate; soya oil; taurine; threonine; triglycerides medium-chain; tryptophan; tyrosine; valine; zinc sulfate | 3 |
| 有效成分組合（註冊名單原文） | alanine; arginine; aspartic acid; calcium chloride dihydrate; glucose (as monohydrate); glutamic acid; glycine; histidine (as hydrochloride); isoleucine; leucine; lysine (as hydrochloride); magnesium acetate tetrahydrate; methionine; omega-3-acid triglycerides; phenylalanine; potassium acetate; proline; serine; sodium acetate trihydrate; sodium chloride; sodium dihydrogen phosphate dihydrate; sodium hydroxide; soya oil; threonine; triglycerides medium-chain; tryptophan; valine; zinc acetate dihydrate | 3 |
| 有效成分組合（註冊名單原文） | alanine; arginine; aspartic acid; calcium chloride dihydrate; glucose (as monohydrate); glutamic acid; glycine; histidine; isoleucine; leucine; lysine (as acetate); magnesium chloride hexahydrate; methionine; olive oil, refined; phenylalanine; potassium chloride; proline; serine; sodium acetate trihydrate; sodium glycerophosphate; soya oil; threonine; tryptophan; tyrosine; valine | 2 |
| 有效成分組合（註冊名單原文） | alanine; arginine; aspartic acid; calcium chloride dihydrate; cysteine; glucose monohydrate; glutamic acid; glycine; histidine; isoleucine; leucine; lysine; magnesium acetate tetrahydrate; methionine; ornithine hydrochloride; phenylalanine; potassium acetate; proline; serine; sodium chloride; sodium glycerophosphate; soya oil and olive oil; taurine; threonine; tryptophan; tyrosine; valine | 2 |
| 有效成分組合（註冊名單原文） | calcium 2-oxo-3-phenylpropionate; calcium 3-methyl-2-oxobutyrate; calcium 3-methyl-2-oxovalerate; calcium 4-methly-2-oxovalerate; calcium DL-2-hydroxy-4methyl-thiobutyrate; histidine; lysine (as acetate); threonine; tryptophan; tyrosine | 1 |
| 有效成分組合（註冊名單原文） | 其餘 18 項 | 18 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 9 |
| 註冊證持有商 | B. BRAUN MEDICAL (HK) LTD | 9 |
| 註冊證持有商 | BAXTER HEALTHCARE LIMITED | 6 |
| 註冊證持有商 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 5 |
| 註冊證持有商 | FALKAN MEDICAL LIMITED | 2 |
| 註冊證持有商 | 其餘 2 項 | 2 |
| 製劑類別 | 複方 | 33 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 33 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-histidine-1 -->

## 安全性考量

- **知識圖譜標示的潛在禁忌疾病**（來自 TxGNN 知識圖譜的藥物—疾病關聯，非仿單內容）：腎臟疾病（含慢性腎臟病、末期腎衰竭）、高鈣血症與腎鈣沉著症、腎結石、急性尿酸腎病變、心臟與心血管疾病、地高辛中毒、心室顫動、苯酮尿症及苯丙胺酸代謝異常、結節病、磷代謝異常。

其餘安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 兩項預測目前都只有模型分數支持：胃輕癱無臨床試驗，唯一文獻也不支持；硬化性膽管炎的前臨床證據反而提示補充 Histidine 可能有害。
- 缺乏作用機轉與仿單安全性資料，目前不足以推進。

**若要推進需要：**
- 補齊 Histidine 的作用機轉資料（MOA）
- 取得香港衛生署仿單的警語與禁忌資料
- 針對胃輕癱，找出 Histidine 與胃動力調控之間的機轉證據
- 針對硬化性膽管炎，先釐清補充 Histidine 是否會增加組胺訊號、加重疾病（方向性驗證）
- 在有機轉依據後，再規劃前臨床或小型探索性試驗

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「共 20 張有效單一成分許可證，此處僅列出前 5 張。」→「香港含本藥成分的許可證皆為複方，張數與有效張數見」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 33 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

