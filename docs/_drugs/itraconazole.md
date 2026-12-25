---
layout: default
title: Itraconazole
parent: 僅模型預測 (L5)
nav_order: 492
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-15
monitor_inn: "ITRACONAZOLE"
predicted_indications: ["pneumocystosis"]
description: "Itraconazole：預測新適應症為肺囊蟲病 (pneumocystosis)（證據等級 L5）。香港藥劑製品註冊：20 張（有效 19 張）"
---

# Itraconazole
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

## Itraconazole: 肺囊蟲病 (pneumocystosis)
{: .text-alpha }

## 一句話總結

Itraconazole（衣康唑）是三唑類抗黴菌藥，原本用於念珠菌症、組織漿菌症、麴菌症、芽生菌症等多種黴菌感染。
TxGNN 模型預測它可能對**肺囊蟲病 (Pneumocystosis)** 有效，但目前**沒有臨床試驗**，文獻共 **20 篇**，多為間接相關的綜述與病例報告，**沒有直接證據**顯示它對肺囊蟲有效。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 肺囊蟲病 (pneumocystosis) |
| TxGNN 預測分數 | 0.9934 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 19 張／共 20 張） |
| 許可證數 | 20 張（有效 19 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Itraconazole 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「體外研究顯示，itraconazole 可抑制依賴細胞色素 P450 的麥角固醇合成，而麥角固醇是真菌細胞膜的重要成分。」英文原文："In vitro studies have demonstrated that itraconazole inhibits the cytochrome P450-dependent synthesis of ergosterol, which is a vital component of fungal cell membranes."（[DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0)，版本日期 2026-07-13；查閱日期 2026-11-19）。一般而言，Itraconazole 抑制黴菌的羊毛固醇 14-α 去甲基酶（CYP51），阻斷麥角固醇（ergosterol）合成，進而破壞黴菌細胞膜。

但這個預測在機轉上**並不成立**。肺囊蟲（Pneumocystis jirovecii）的細胞膜缺乏麥角固醇，主要使用膽固醇等其他固醇類，因此唑類藥物的作用機轉預期對它無效。肺囊蟲病的標準用藥仍是 trimethoprim-sulfamethoxazole。

TxGNN 模型（深度學習）給出的高分（0.9934）可能反映模型從肺囊蟲病與組織漿菌症、麴菌症等其他黴菌感染等相關疾病之間學到的相似性，而不是真正的生物學證據。檢索到的文獻多為移植、HIV、嗜中性白血球低下患者的預防與伺機性感染綜述，Itraconazole 在其中是用來涵蓋其他黴菌，而非肺囊蟲。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

下表列出較相關的文獻（優先列出綜述與對照試驗）。整體而言，沒有任何一篇直接證明 Itraconazole 對肺囊蟲有效。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [11737382](https://pubmed.ncbi.nlm.nih.gov/11737382/) | 2001 | 隨機雙盲 Phase 3 試驗（資料中尚未分類） | HIV Medicine | Itraconazole 膠囊用於 HIV 感染者預防深部黴菌感染；主題為黴菌預防，非肺囊蟲 |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Review | Clin Pharmacokinet | 抗黴菌藥在肺部上皮襯液的穿透性比較 |
| [21418688](https://pubmed.ncbi.nlm.nih.gov/21418688/) | 2010 | Review | BMJ Clin Evid | HIV 患者伺機性感染的一級與二級預防 |
| [15250025](https://pubmed.ncbi.nlm.nih.gov/15250025/) | 2004 | Review | Clin Infect Dis | 嗜中性白血球低下發燒的抗微生物預防；肺囊蟲以 TMP-SMX 預防效果佳 |
| [8397916](https://pubmed.ncbi.nlm.nih.gov/8397916/) | 1993 | Review | Curr Clin Top Infect Dis | 骨髓移植受者感染的預防與治療 |
| [8016481](https://pubmed.ncbi.nlm.nih.gov/8016481/) | 1993 | Review | Semin Respir Infect | 肺移植後感染的預防與處置 |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Review | Drugs | 全身性原蟲感染的治療與預防，含肺囊蟲 |
| [2233233](https://pubmed.ncbi.nlm.nih.gov/2233233/) | 1990 | Case series | Medicine | AIDS 合併瀰漫性組織漿菌症的臨床表現與治療 |
| [26036497](https://pubmed.ncbi.nlm.nih.gov/26036497/) | 2015 | Cohort | Transplant Proc | 腎臟移植後侵入性黴菌感染的單中心經驗 |
| [36891307](https://pubmed.ncbi.nlm.nih.gov/36891307/) | 2023 | 病例報告與文獻回顧 | Front Immunol | STAT1 突變兒童的 T. marneffei 與肺囊蟲合併感染 |

---

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分製劑，各許可證狀態見下表（張數見本頁快速總覽與「香港上市資訊」的許可證表）。資料中未載明劑型與核准適應症文字，以下列出 5 張主要許可證：

<!-- review:begin hk-lic-20261117-itraconazole-1 -->

> **查核更正（2026-12-01）**：原文為「香港共有 19 張有效許可證，皆為單一成分製劑，無已註銷者。」。已更正：HK-56489 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 2026-12-01 更新：拿掉寫死的許可證張數與狀態字樣，最新情況見本頁快速總覽與許可證表。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-itraconazole-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-51056 | SPORANOX CAP 100MG | 單一成分 | JOHNSON & JOHNSON (HONG KONG) LTD. | 有效 |
| HK-50434 | CANDITRAL CAP 100MG | 單一成分 | SB PHARMA LIMITED | 有效 |
| HK-54674 | ITRANSTAD CAP 100MG | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-63889 | ITRAZOL ORAL SOLUTION 10MG/ML | 單一成分 | HIND WING CO LTD | 有效 |
| HK-50850 | ITRACIN TAB 100MG | 單一成分 | EUROPHARM LAB CO LTD | 有效 |

上表列出其中 5 張（共 20 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-itraconazole-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Itraconazole 在資料中有 20 項註冊，其中 19 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | itraconazole | 19 |
| 註冊證持有商 | HIND WING CO LTD | 2 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 2 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 1 |
| 註冊證持有商 | SB PHARMA LIMITED | 1 |
| 註冊證持有商 | HEALTH ALLIANCE INTERNATIONAL CO LTD | 1 |
| 註冊證持有商 | 其餘 12 項 | 12 |
| 製劑類別 | 單一成分 | 19 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 19 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-itraconazole-1 -->

## 安全性考量

- **知識圖譜標示的相關疾病風險**（來自知識圖譜的禁忌關聯，非仿單文字）：
  - 心血管：長 QT 症候群、尖端扭轉型心律不整、充血性心衰竭、心肌病變、冠狀動脈疾病、心肌缺血、心臟瓣膜疾病
  - 肝腎：肝病、藥物性肝損傷、腎病、腎功能不全
  - 其他：慢性阻塞性肺病、周邊神經病變、低血鉀、高血鈣、聽力與視力障礙
- **藥物交互作用**：共查得 100 筆，其中列出的 20 筆含以下重要者：
  - 嚴重（Major）：Loperamide、Triamcinolone、Budesonide
  - 中度（Moderate）：Famotidine、Ranitidine、Cimetidine、Omeprazole、Rabeprazole（制酸劑可能降低膠囊吸收）、Hydrocortisone、Dexamethasone、Betamethasone、Aprepitant、Alosetron
  - 輕微（Minor）：Metformin、Pioglitazone、Amphotericin B、Chlorpropamide

其餘警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 肺囊蟲缺乏麥角固醇，唑類藥物的機轉預期無效；TxGNN 高分較可能反映網絡鄰近性，而非真正的藥理關聯。
- 沒有臨床試驗，文獻也無直接證據，證據等級僅為 L4。標準治療 TMP-SMX 已確立。

**若要推進需要：**
- 體外或動物實驗，證明 Itraconazole 對 Pneumocystis 有活性
- 補充作用機轉資料，並釐清肺囊蟲對唑類的敏感性
- 取得香港仿單的警語與禁忌資料，完成安全性篩選（尤其是 QT 延長與心衰竭風險）
- 如有 TMP-SMX 不耐受族群的需求，再評估是否值得探索

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「香港共有 19 張有效許可證，皆為單一成分製劑，無已註銷者。」→「香港含本藥成分的許可證皆為單一成分製劑，其中 HK-5648」 | 更正（2026-12-01 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 19 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

