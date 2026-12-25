---
layout: default
title: Dextromethorphan
parent: 僅模型預測 (L5)
nav_order: 271
drugbank_id: DB00514
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "Dextromethorphan"
predicted_indications: ["nasal cavity disease", "faucial diphtheria", "trigeminal autonomic cephalalgia", "cervical disc degenerative disorder", "allergic urticaria"]
description: "Dextromethorphan：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：129 張（有效 128 張）"
---

# Dextromethorphan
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

## Dextromethorphan: 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Dextromethorphan（右美沙芬）是常見的中樞性鎮咳藥，原本用於過敏性鼻炎、血管運動性鼻炎、咽炎、感冒、鼻咽炎等上呼吸道相關症狀。
TxGNN 模型預測它可能對**鼻腔疾病 (Nasal Cavity Disease)** 有效，
但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 128 張／共 129 張） |
| 許可證數 | 129 張（有效 128 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 dextromethorphan hydrobromide, bupropion hydrochloride（含 Dextromethorphan 的複方） 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Dextromethorphan 是 NMDA 受體（一種離子型麩胺酸受體）的非競爭性拮抗劑及 sigma-1 受體促效劑。Dextromethorphan 治療 MDD 及阿茲海默症所致失智症相關躁動的機轉尚不清楚。」英文原文："Dextromethorphan is an uncompetitive antagonist of the NMDA receptor (an ionotropic glutamate receptor) and a sigma-1 receptor agonist. The mechanism of dextromethorphan in the treatment of MDD and agitation associated with dementia due to Alzheimer’s disease is unclear."（[DailyMed: Auvelity (dextromethorphan hydrobromide, bupropion hydrochloride) prescribing information, Axsome Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcefda7c-9a68-278e-e053-2995a90aec79)，版本日期 2026-08-17；查閱日期 2026-11-19）。根據已知資訊，Dextromethorphan 為單一成分藥物，已用於鼻炎、感冒等上呼吸道症狀，一般認為其鎮咳作用可能與中樞性機轉（如 NMDA 受體拮抗、sigma-1 受體活性）有關，但這些在本次資料中無法驗證。

「鼻腔疾病」是範圍很廣、不具體的疾病分類，與藥物現有的鼻炎、鼻咽炎適應症高度重疊。因此這個高分預測較可能是現有適應症類別的重述，而非真正的新用途。

模型分數雖然很高（0.9998），但該分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據，也不是新的臨床證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，列出其中部分。各許可證均未提供劑型與核准適應症文字。

<!-- review:begin hk-lic-20261117-dextromethorphan-1 -->

> **查核更正（2026-11-24）**：原文為「以下為資料中的 20 張許可證（皆為有效、單一成分），列出其中 5 張。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-dextromethorphan-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-55879 | NOSPAN TAB 30MG (MALAYSIA) | 單一成分 | YUNG SHIN CO LTD | 有效 |
| HK-57457 | METHON TAB 30MG | 單一成分 | KAI YUEN PHARMACEUTICAL CO | 有效 |
| HK-67850 | MESUPHY TABLETS 30MG | 單一成分 | WELLDONE PHARMACEUTICALS LIMITED | 有效 |
| HK-59585 | DEXTROMETHORPHAN SYRUP 15MG/5ML | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-63923 | ANCO TABLETS 30MG | 單一成分 | HITPHARM PHARMACEUTICAL CO LTD | 有效 |

上表列出其中 5 張（共 129 張）。

<!-- licenses:end -->

從品名可見，產品包含錠劑（15 mg、30 mg）、糖漿、酏劑與口服溶液。

<!-- review:begin hk-lf-20261225-dextromethorphan-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Dextromethorphan 在資料中有 129 項註冊，其中 128 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | dextromethorphan hydrobromide | 44 |
| 有效成分組合（註冊名單原文） | dextromethorphan hydrobromide; ephedrine hydrochloride; promethazine hydrochloride | 20 |
| 有效成分組合（註冊名單原文） | dextromethorphan hydrobromide; guaifenesin | 11 |
| 有效成分組合（註冊名單原文） | ammonium chloride; chlorphenamine maleate; dextromethorphan hydrobromide | 5 |
| 有效成分組合（註冊名單原文） | bromhexine hydrochloride; caffeine; carbinoxamine maleate; dextromethorphan hydrobromide; ephedrine hydrochloride; papaverine hydrochloride | 3 |
| 有效成分組合（註冊名單原文） | bromhexine hydrochloride; dextromethorphan hydrobromide | 3 |
| 有效成分組合（註冊名單原文） | 其餘 28 項 | 42 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 15 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 14 |
| 註冊證持有商 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 8 |
| 註冊證持有商 | MARCHING PHARMACEUTICAL LIMITED | 8 |
| 註冊證持有商 | WELLDONE PHARMACEUTICALS LIMITED | 7 |
| 註冊證持有商 | 其餘 36 項 | 76 |
| 製劑類別 | 複方 | 84 |
| 製劑類別 | 單一成分 | 44 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 128 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-dextromethorphan-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（非仿單內容）：高血壓、長 QT 症候群、尖端扭轉型心室頻脈、肝衰竭、肝病、癲癇、慢性阻塞性肺病、支氣管炎、腎臟病、胃潰瘍／消化性潰瘍、胰臟炎、糖尿病（含酮酸中毒）、甲狀腺功能低下、腎上腺皮質功能不足、良性攝護腺增生、血小板低下等。這些來自模型圖譜，需與仿單核對。
- **藥物交互作用**：共記錄 100 筆，其中 Major 等級包括：
  - 血清素相關藥物：Dexfenfluramine、Fenfluramine、Lorcaserin、Sibutramine
  - 5-HT3 拮抗劑：Dolasetron、Granisetron、Ondansetron、Palonosetron
- **中度交互作用**（例）：Bupropion、Morphine、Cimetidine、Metoclopramide、Opium、Phentermine 等。
- 主要警語與正式禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型（L5），沒有臨床試驗或文獻佐證；「鼻腔疾病」過於籠統，且與現有鼻炎類適應症重疊，不構成明確的新用途。
- 作用機轉與香港仿單的警語、禁忌資料皆缺漏，無法進行安全性篩選。

**若要推進需要：**
- 取得 DrugBank 的作用機轉資料，驗證機轉連結
- 下載並解析香港衛生署仿單，補齊警語、禁忌與核准適應症
- 將「鼻腔疾病」具體化為明確的疾病（如特定鼻炎或鼻竇疾病），再進行文獻與試驗檢索
- 評估血清素類與 CYP2D6 相關交互作用的風險管控

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「以下為資料中的 20 張許可證（皆為有效、單一成分），列出其中 5 張。」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Auvelity (dextromethorphan hydrobromide, bupropion hydrochloride) prescribing information, Axsome Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcefda7c-9a68-278e-e053-2995a90aec79) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 128 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

