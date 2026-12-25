---
layout: default
title: Lactulose
parent: 僅模型預測 (L5)
nav_order: 504
evidence_level: L5
indication_count: 8
monitor_inn: "LACTULOSE"
predicted_indications: ["acute urate nephropathy", "nephrolithiasis", "obstructive jaundice", "bile duct disease", "biliary tract disease", "hyperphosphatemia (disease)", "exercise-induced malignant hyperthermia", "bile duct neoplasm"]
last_modified_at: 2026-11-24
description: "Lactulose：預測新適應症為Acute urate nephropathy（證據等級 L5）。香港藥劑製品註冊：13 張（有效 13 張）"
---

# Lactulose
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Lactulose: Acute urate nephropathy
{: .text-alpha }

## 一句話總結

Lactulose（乳果糖）在知識圖譜中記錄的原有用途為肝性腦病變、肝昏迷與便秘。
TxGNN 模型預測它可能對**阻塞性黃疸 (Obstructive Jaundice)** 有效，
目前有 **0 個臨床試驗**和 **19 篇文獻**支持這個方向，其中直接以阻塞性黃疸為對象的研究包含數項小型臨床及動物研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Acute urate nephropathy |
| TxGNN 預測分數 | 0.9989 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 13 張／共 13 張） |
| 許可證數 | 13 張（有效 13 張） |
| 建議決策 | Hold（列為研究性問題，待確認研究設計後再評估） |

> 說明：本報告以預測分數排名第 3 的阻塞性黃疸為主要分析對象。排名第 1、2 的「急性尿酸腎病變」與「腎結石」目前沒有任何臨床試驗或文獻支持，因此不作為主要方向。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Lactulose 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Lactulose可降低血氨濃度，並減輕門體性腦病的程度。這些作用被認為是以下因素的結果：lactulose在結腸中被細菌分解，使結腸內容物酸化。」英文原文："Lactulose causes a decrease in blood ammonia concentration and reduces the degree of portalsystemic encephalopathy. These actions are considered to be results of the following: Bacterial degradation of lactulose in the colon acidifies the colonic contents."（[DailyMed: Enulose (lactulose) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fa3aae7c-6f98-4fbb-85dc-32affe9874d5)，版本日期 2024-12-18；查閱日期 2026-11-19）。根據已知資訊，lactulose 是一種不被吸收的雙糖，常作為滲透性瀉劑與降低血氨的藥物使用，其在肝性腦病變與便秘的角色已為臨床所熟知。

阻塞性黃疸時，腸道缺少膽鹽，腸道屏障受損，容易發生內毒素吸收與細菌移位。內毒素血症被認為與術後腎功能惡化有關。已有研究提出，lactulose 可能降低腸腔內毒素負荷、保護腸道屏障，進而減少術後併發症。體外研究（PMID 2311978）也顯示 lactulose 可抑制內毒素誘發的單核球 TNF 產生。

需要留意的是，這類效益較可能是**手術前後的支持性作用**，而非治療黃疸本身。此外，一篇 1997 年的回顧（PMID 9145459）指出，lactulose 的腎保護效果在臨床研究中至今未被確證；另有大鼠研究（PMID 2614579）發現 lactulose 並未能預防膽汁梗塞或轉氨酶上升。證據方向並不一致。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下表列出最相關的文獻（臨床研究優先，其次為回顧與動物研究）。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [2032107](https://pubmed.ncbi.nlm.nih.gov/2032107/) | 1991 | 多中心前瞻性隨機研究（設計待確認） | Br J Surg | 102 位阻塞性黃疸手術病人隨機分為術前 lactulose、去氧膽酸鈉與無特殊處理三組，評估預防術後腎功能障礙 |
| [3768644](https://pubmed.ncbi.nlm.nih.gov/3768644/) | 1986 | 實驗＋臨床研究 | Br J Surg | 24 位病人（12 位使用 lactulose）；lactulose 組的內毒素血症顯著降低 |
| [12957136](https://pubmed.ncbi.nlm.nih.gov/12957136/) | 2003 | 臨床／機轉研究 | J Surg Res | 以 23 隻兔子膽管結紮模型評估 lactulose 對內毒素血症與細菌移位的作用 |
| [23297639](https://pubmed.ncbi.nlm.nih.gov/23297639/) | 2012 | 臨床研究 | Zh Mikrobiol Epidemiol Immunobiol | 評估膽管減壓合併 lactulose 對機械性黃疸病人腸道微生態的影響 |
| [9145459](https://pubmed.ncbi.nlm.nih.gov/9145459/) | 1997 | 回顧 | Scand J Gastroenterol Suppl | 指出 lactulose 的腎保護效果在臨床研究中尚未被確證 |
| [15782993](https://pubmed.ncbi.nlm.nih.gov/15782993/) | 2005 | 回顧 | Hepato-gastroenterology | 主張術前應充分補水並給予 lactulose 以預防術後腎功能障礙 |
| [12598962](https://pubmed.ncbi.nlm.nih.gov/12598962/) | 2002 | 動物研究（大鼠） | Pediatr Surg Int | 評估褪黑激素與 lactulose 對阻塞性黃疸大鼠肝腎的影響 |
| [10576346](https://pubmed.ncbi.nlm.nih.gov/10576346/) | 1999 | 動物研究（大鼠） | Hepato-gastroenterology | 比較去氧膽酸鈉、lactulose 與麩醯胺酸對膽管結紮大鼠細菌移位的作用 |
| [2614579](https://pubmed.ncbi.nlm.nih.gov/2614579/) | 1989 | 實驗研究（大鼠） | J Pathol | polymyxin B、neomycin、lactulose 未能預防膽管結紮後的膽汁梗塞與轉氨酶上升 |
| [8944448](https://pubmed.ncbi.nlm.nih.gov/8944448/) | 1996 | 臨床與實驗研究 | Br J Surg | 阻塞性黃疸造成腸道屏障功能障礙，內引流後可改善（未直接測試 lactulose） |

## 香港上市資訊

資料顯示 lactulose 在香港含本藥成分的許可證皆為單一成分（張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表），但各許可證均未提供核准適應症文字與劑型，因此無法由許可證確認其核准用途。以下列出 5 張主要許可證：

<!-- review:begin hk-lic-20261201s-lactulose-1 -->

> **查核更正（2026-12-01）**：原文為「資料顯示 lactulose 在香港有 13 張單一成分的有效許可證，」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-lactulose-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-32072 | DUPHALAC ORAL LIQ | 單一成分 | ABBOTT LAB LTD | 有效 |
| HK-43381 | PMS-LACTULOSE SOLUTION 667MG/ML | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-52805 | DHACTULOSE SYRUP 3.35G/5ML | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-55625 | OREALAC ORAL SOLUTION 10G/15ML | 單一成分 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL… | 有效 |
| HK-67979 | LALALAX ORAL SOLUTION 10G/15ML | 單一成分 | FP HEALTHCARE LIMITED | 有效 |

上表列出其中 5 張（共 13 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-lactulose-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Lactulose 在資料中有 13 項註冊，其中 13 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | lactulose | 13 |
| 註冊證持有商 | FP HEALTHCARE LIMITED | 2 |
| 註冊證持有商 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL LABORATORIES LIMITED | 2 |
| 註冊證持有商 | TRENTON-BOMA LTD | 1 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 1 |
| 註冊證持有商 | HOVID LIMITED | 1 |
| 註冊證持有商 | 其餘 6 項 | 6 |
| 製劑類別 | 單一成分 | 13 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 13 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-lactulose-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單內容）：糖尿病、糖尿病酮酸中毒、闌尾炎、半乳糖血症、肝糖儲積症、G6PD 缺乏症、胱胺酸尿症、葡萄糖－半乳糖吸收不良。
- **藥物交互作用**：共查得 100 筆，以下為部分範例，多數為中度等級。
  - 中度：Abiraterone、Tramadol、Acetazolamide、Hydrocortisone、Salbutamol、Hydrochlorothiazide、Amiloride、Amiodarone
  - 輕度：Sodium citrate

其他警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 阻塞性黃疸確有直接研究，包括一項 102 人的前瞻性隨機研究（PMID 2032107）及數項小型臨床研究，但多為 1980–2000 年代的舊資料，設計與結果尚未從全文確認，且有回顧與動物研究顯示效果未被確證，故列為 L3，適合作為研究性問題而非直接推進。
- 其餘預測（急性尿酸腎病變、腎結石、運動誘發惡性高熱）缺乏任何研究或合理機轉，僅為模型預測。

**若要推進需要：**
- 取得 PMID 2032107 與 3768644 全文，確認研究設計、主要終點（術後腎功能、內毒素）與結果方向
- 系統性搜尋近年的隨機對照試驗與統合分析
- 補充 lactulose 的作用機轉資料與香港仿單的警語、禁忌與核准適應症
- 若推進，需明確界定其定位為圍手術期支持性治療，並訂定糖尿病與電解質失衡等族群的監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Enulose (lactulose) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fa3aae7c-6f98-4fbb-85dc-32affe9874d5) |
| 2026-12-01 | 「13 張單一成分的有效許可證」→「皆為單一成分」＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 13 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

