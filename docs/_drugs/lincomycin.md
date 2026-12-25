---
layout: default
title: Lincomycin
parent: 僅模型預測 (L5)
nav_order: 532
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "LINCOMYCIN"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia"]
description: "Lincomycin：預測新適應症為高澱粉酶血症 (hyperamylasemia)（證據等級 L5）。香港藥劑製品註冊：7 張（有效 6 張）"
---

# Lincomycin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Lincomycin: 高澱粉酶血症 (hyperamylasemia)
{: .text-alpha }

## 一句話總結

Lincomycin（林可黴素）是一種林可胺類抗生素，原本用於肺炎鏈球菌、葡萄球菌與鏈球菌感染。
TxGNN 模型預測它可能對**高澱粉酶血症 (Hyperamylasemia)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，屬於純模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 高澱粉酶血症 (hyperamylasemia) |
| TxGNN 預測分數 | 0.9914 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 7 張） |
| 許可證數 | 7 張（有效 6 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Lincomycin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Lincomycin透過與細菌核糖體50S次單元的23S RNA結合，抑制細菌蛋白質合成。Lincomycin在體外主要具抑菌作用。」英文原文："Lincomycin inhibits bacterial protein synthesis by binding to the 23S RNA of the 50S subunit of the bacterial ribosome. Lincomycin is predominantly bacteriostatic in vitro."（[DailyMed: Lincocin (lincomycin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c01906fa-2c73-4c13-9765-2fd06628d263)，版本日期 2025-03-10；查閱日期 2026-11-19）。依一般藥理知識，Lincomycin 是林可胺類抗生素，透過結合細菌 50S 核糖體次單元來抑制蛋白質合成，對革蘭氏陽性菌感染有效。

高澱粉酶血症是一種檢驗數值異常，通常反映胰臟或唾液腺病變，或腎臟清除率下降，並非細菌性疾病。**現有資料無法支持兩者之間存在機轉上的連結。** 若要找關聯，也只能推測為「治療造成胰臟炎的感染原因」，這屬於間接且高度推測的說法。

高分預測來自 TxGNN 模型（深度學習），可能只是反映模型在相關疾病之間學到的相似性，而非生物學證據。

此外，同一模型對 Lincomycin 的其他高分預測（多株性高黏滯症候群，0.9914；先天性無白蛋白血症，0.9906）同樣沒有任何試驗或文獻支持，機轉上也無合理連結，顯示這些預測應審慎看待。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-55681 | LINCOMYCIN INJ 300MG/ML | 單一成分 | DELTAPHARM LIMITED | 有效 |
| HK-61712 | LINCOMYCIN SOLUTION FOR INJECTION 300MG/ML (TA FONG) | 單一成分 | YAT SENG TRADING CO | 有效 |
| HK-66152 | LINCOMYCIN SOLUTION FOR INJECTION 3000MG/10ML | 單一成分 | KAI YUEN PHARMACEUTICAL LIMITED | 有效 |
| HK-60253 | LINCO INJ 300MG/ML | 單一成分 | ATLANTIC PHARMACEUTICAL LIMITED | 有效 |
| HK-41155 | TAMCOCIN CAP 500MG | 單一成分 | PERFECT GROUPS LTD | 已註銷 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

另有 2 張許可證（HK-18144、HK-54939，後者為獸用產品），含本藥成分的許可證包括單一成分與複方製劑，各許可證狀態見上表（張數見本頁快速總覽與「香港上市資訊」的許可證表）。

<!-- review:begin hk-lic-20261117-lincomycin-1 -->

> **查核更正（2026-12-01）**：原文為「共 7 張，皆為有效的單方製劑。」。已更正：HK-41155 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 2026-12-01 更新：拿掉寫死的許可證張數與狀態字樣，最新情況見本頁快速總覽與許可證表。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-lincomycin-1 -->

---

<!-- review:begin hk-lf-20261225-lincomycin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Lincomycin 在資料中有 7 項註冊，其中 6 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | lincomycin (as hydrochloride) | 5 |
| 有效成分組合（註冊名單原文） | lincomycin (as hydrochloride); spectinomycin (as hydrochloride) | 1 |
| 註冊證持有商 | DELTAPHARM LIMITED | 1 |
| 註冊證持有商 | YAT SENG TRADING CO | 1 |
| 註冊證持有商 | KAI YUEN PHARMACEUTICAL LIMITED | 1 |
| 註冊證持有商 | ATLANTIC PHARMACEUTICAL LIMITED | 1 |
| 註冊證持有商 | WILCOME PHARMACEUTICAL CO LTD | 1 |
| 註冊證持有商 | 其餘 1 項 | 1 |
| 製劑類別 | 單一成分 | 5 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-lincomycin-1 -->

## 安全性考量

- **知識圖譜標示的相關疾病禁忌**：肝衰竭、困難梭狀芽孢桿菌結腸炎、新生兒壞死性腸炎、結腸炎、消化系統疾病、腸道疾病。這些來自知識圖譜的藥物—疾病關聯，並非仿單原文。
- **藥物交互作用**：共查得 21 筆。
  - 中度：Balsalazide、Picosulfuric acid、Attapulgite、Kaolin、Erythromycin、Ethinylestradiol
  - 其餘 15 筆（如 Warfarin、Metformin、Morphine、Lidocaine、Simvastatin 等）嚴重度未知，需進一步確認。

仿單中的警語與禁忌資料尚待取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 僅有模型預測（L5），沒有任何臨床試驗或文獻，且機轉上無合理連結（細菌核糖體抑制劑 vs. 非細菌性的檢驗異常）。
- 知識圖譜顯示本藥與多種腸胃道疾病有禁忌關聯，風險效益不明。

**若要推進需要：**
- 取得詳細的作用機轉資料（MOA）
- 取得香港仿單的警語、禁忌與核准適應症
- 文獻回顧，確認是否有任何支持 Lincomycin 與高澱粉酶血症關聯的研究
- 在取得任何實證之前，不建議啟動安全性篩選或進一步開發

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「共 7 張，皆為有效的單方製劑。」→「含本藥成分的許可證包括單一成分與複方製劑，其中 HK-411」 | 更正（2026-12-01 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lincocin (lincomycin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c01906fa-2c73-4c13-9765-2fd06628d263) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

