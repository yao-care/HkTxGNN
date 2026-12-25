---
layout: default
title: Cidofovir
parent: 僅模型預測 (L5)
nav_order: 196
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "CIDOFOVIR"
predicted_indications: ["sclerosing cholangitis", "rheumatoid arthritis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
description: "Cidofovir：預測新適應症為硬化性膽管炎 (sclerosing cholangitis)（證據等級 L5）."
---

# Cidofovir
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Cidofovir: 硬化性膽管炎 (sclerosing cholangitis)
{: .text-alpha }

## 一句話總結

Cidofovir 是一種核苷酸類似物抗病毒藥物，香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表，但本次整理的資料未載明其核准適應症。
TxGNN 模型預測它可能對**硬化性膽管炎 (Sclerosing Cholangitis)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅為模型預測。

<!-- review:begin hk-lic-20261201s-cidofovir-1 -->

> **查核更正（2026-12-01）**：原文為「香港已有 1 張上市許可證，」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-cidofovir-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 預測新適應症 | 硬化性膽管炎 (sclerosing cholangitis) |
| TxGNN 預測分數 | 0.9994 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Cidofovir 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Cidofovir 經由選擇性抑制病毒 DNA 合成而抑制巨細胞病毒（CMV）複製。生化數據支持 cidofovir 的細胞內活性代謝物 cidofovir diphosphate 會選擇性抑制 CMV DNA 聚合酶。」英文原文："Cidofovir suppresses cytomegalovirus (CMV) replication by selective inhibition of viral DNA synthesis. Biochemical data support selective inhibition of CMV DNA polymerase by cidofovir diphosphate, the active intracellular metabolite of cidofovir."（[DailyMed: Cidofovir (cidofovir anhydrous) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56541229-8c1a-4550-8951-2415ed08e7e9)，版本日期 2021-04-15；查閱日期 2026-11-19）。Cidofovir 一般被認為是核苷酸類似物，可抑制病毒 DNA 聚合酶，主要用於抗病毒治療。

一個可能的間接關聯是：免疫功能低下的患者中，CMV 等病毒感染可能與繼發性硬化性膽管炎有關，抗病毒藥物或許因此有用。但這只是推測，本次整理的資料並不支持。原發性硬化性膽管炎並非已知由病毒驅動的疾病，因此高分預測的機轉基礎薄弱。

其他排名較高的預測同樣缺乏支持：

- **類風濕性關節炎（分數 0.9982，L4）**：檢索到的 5 篇文獻並未顯示 cidofovir 對類風濕性關節炎有效。它們談的是移植後 CMV 感染（使用 leflunomide）、藥物的視網膜毒性與疣，關聯很可能只是因 leflunomide 同時出現而造成的共現假象。
- **Colobomatous microphthalmia-rhizomelic dysplasia syndrome（0.9962，L5）** 與 **Brachydactyly-syndactyly syndrome（0.9949，L5）**：均為罕見的先天發育異常，抗病毒藥物沒有合理的作用機制，很可能是網路預測的假象。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

針對首要預測（硬化性膽管炎），目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67379 | CIDOFOVIR INJECTION USP 375MG/5ML | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-cidofovir-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Cidofovir 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | cidofovir | 1 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-cidofovir-1 -->

## 安全性考量

- **知識圖譜標示的潛在禁忌疾病**（來自藥物－疾病關聯資料，並非仿單內容）：腎臟疾病、輸尿管積膿、酸中毒、後天性乳酸中毒。
- **藥物交互作用**：共查得 55 筆，其中多數為 Major 等級，主要涉及具腎毒性的藥物，例如：
  - Amphotericin B（含脂質複合物、膽固醇硫酸酯、脂質體等劑型）
  - 胺基糖苷類：Kanamycin、Neomycin、Streptomycin
  - Polymyxin B、Vancomycin
  - 水楊酸類：Mesalazine、Balsalazide、Olsalazine、Sulfasalazine
  - 鐵螯合劑：Deferasirox、Deferoxamine
  - 顯影劑與放射性藥物：Diatrizoate、Iodipamide、Iobenguane (I-131)
  - Moderate 等級：Exenatide、Trospium
- 預測資料指出，cidofovir 的腎毒性是重要的安全疑慮，與上述藥物併用時需特別留意。

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 首要預測僅有模型分數，沒有任何臨床試驗或文獻，證據等級為 L5，機轉上也缺乏合理連結。
- 該藥具有明顯腎毒性疑慮，且多種交互作用屬 Major 等級，在缺乏證據的情況下不宜推進。

**若要推進需要：**
- 取得香港仿單的警語、禁忌症與核准適應症資料。
- 補充作用機轉資料（例如 DrugBank），以分析機轉關聯。
- 針對硬化性膽管炎，特別是與病毒感染相關的繼發性類型，進行系統性文獻回顧與前臨床驗證。
- 如要推進，需先擬定腎功能監測與避免併用腎毒性藥物的計畫。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Cidofovir (cidofovir anhydrous) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56541229-8c1a-4550-8951-2415ed08e7e9) |
| 2026-12-01 | 「已有 1 張上市許可證」→ 指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

