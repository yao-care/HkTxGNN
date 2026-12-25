---
layout: default
title: Tramadol
parent: 僅模型預測 (L5)
nav_order: 893
drugbank_id: DB00193
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-15
description: "Tramadol：預測新適應症為肢中段發育不良 Hunter-Thompson 型 (Acromesomelic Dysplasia…（證據等級 L5）。原適應症：骨關節炎 (osteoarthritis)、關節病變 (arthropathy)"
monitor_inn: "Tramadol"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "juvenile idiopathic arthritis", "juvenile arthritis due to defect in LACC1", "rheumatoid nodulosis", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis"]
---

# Tramadol
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Tramadol：從骨關節炎到 Hunter-Thompson 型肢中發育不良
{: .text-alpha }

## 一句話總結

Tramadol 是一種鴉片類止痛藥，原本用於骨關節炎與關節病變相關的疼痛。
TxGNN 模型預測它可能對**肢中段發育不良 Hunter-Thompson 型 (Acromesomelic Dysplasia, Hunter-Thompson Type)** 有效，
但目前**沒有任何臨床試驗或直接文獻**支持，這個預測僅來自 TxGNN 模型（深度學習）的計算推論。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 骨關節炎 (osteoarthritis)、關節病變 (arthropathy) |
| 預測新適應症 | 肢中段發育不良 Hunter-Thompson 型 (Acromesomelic Dysplasia, Hunter-Thompson Type) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 44 張／共 45 張） |
| 許可證數 | 45 張（有效 44 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Tramadol 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Tramadol Hydrochloride 延長釋放膠囊含有 tramadol，一種鴉片類促效劑，以及正腎上腺素與血清素再回收抑制劑。雖然其作用模式尚未完全明瞭，但根據動物試驗，至少有兩種互補機制似乎適用：原形藥物及 M1 代謝物與 mu 鴉片類受體結合，以及對正腎上腺素與血清素再回收的微弱抑制。」英文原文："Tramadol Hydrochloride Extended-Release Capsules contain tramadol, an opioid agonist, and an inhibitor of reuptake of norepinephrine and serotonin. Although its mode of action is not completely understood, from animal tests, at least two complementary mechanisms appear applicable: binding of parent and M1 metabolite to mu-opioid receptors and weak inhibition of reuptake of norepinephrine and serotonin."（[DailyMed: Tramadol Hydrochloride Extended-Release (tramadol hydrochloride) prescribing information, Trigen Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0bc7218-3fd0-4646-96f4-25355fc84aa9)，版本日期 2026-01-23；查閱日期 2026-11-19）。根據已知資訊，Tramadol 是 mu 型鴉片受體促效劑，同時抑制血清素與正腎上腺素的再攝取，可提供症狀性的止痛效果。

模型給出高分，可能反映 TxGNN 模型（深度學習）從相關疾病之間學到的相似性，而非生物學上的證據。

Hunter-Thompson 型肢中段發育不良是一種遺傳性骨骼發育疾病，與 GDF5/CDMP1 訊號異常有關。Tramadol 對這條路徑沒有已知作用，最多只能緩解疼痛，不能改變疾病本身。

其他排名前 10 的預測（如短軀幹症、假性軟骨發育不全、幼年型特發性關節炎等）情況類似，同樣沒有機轉連結或直接證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

（排名第 7 的「幼年型特發性關節炎」預測雖有 1 篇文獻，但內容是 ketoprofen 在兒童的研究，並非 Tramadol，不能作為本藥的直接證據。）

---

<!-- review:begin hk-lt-20261225-tramadol-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Tramadol 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00942565](https://clinicaltrials.gov/study/NCT00942565) | Adjuvant Analgesic Effects of Low Dose Tramadol/Acetaminophen Combination After Open Gynaecological Surgery | Phase 4 | Completed | 60 | Department of Anaesthesiology, The University of Hong Kong | 2007-04 – 2012-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-tramadol-1 -->

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。以下列出 5 張代表性許可證，資料中未提供劑型與核准適應症文字。

<!-- review:begin hk-lic-20261117-tramadol-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效的單一成分許可證，皆為已上市狀態。」。已更正：HK-60872 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-tramadol-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-58224 | TRADOLGESIC CAP 50MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-66387 | MYOTRAM 100 SOLUTION FOR INJECTION/INFUSION 100MG/2ML | 單一成分 | HANG LUNG TRADING (H.K.) CO | 有效 |
| HK-35707 | MABRON CAP 50MG | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |
| HK-44533 | SEFMAL CAP 50MG | 單一成分 | HEALTH ALLIANCE INTERNATIONAL CO LTD | 有效 |
| HK-41704 | TRAMADOL 50 STADA CAP 50MG | 單一成分 | STADA PHARMACEUTICALS (ASIA) LIMITED | 有效 |

上表列出其中 5 張（共 45 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-tramadol-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Tramadol 在資料中有 45 項註冊，其中 44 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | tramadol hydrochloride | 32 |
| 有效成分組合（註冊名單原文） | paracetamol; tramadol hydrochloride | 11 |
| 有效成分組合（註冊名單原文） | dexketoprofen (as trometamol); tramadol hydrochloride | 1 |
| 註冊證持有商 | WINGS PHARMACEUTICAL LTD | 5 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 4 |
| 註冊證持有商 | STAR MEDICAL SUPPLIES LTD | 3 |
| 註冊證持有商 | STADA PHARMACEUTICALS (ASIA) LIMITED | 3 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 2 |
| 註冊證持有商 | 其餘 24 項 | 27 |
| 製劑類別 | 單一成分 | 32 |
| 製劑類別 | 複方 | 12 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 44 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-tramadol-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自圖譜關聯，並非仿單內容）：高血壓、癲癇、肝衰竭、肝病、肝硬化、糖尿病酮酸中毒、呼吸衰竭、物質濫用／依賴、酒精戒斷、血清素症候群、顱內高壓、對乙醯胺酚中毒、中樞神經系統感染等。
- **藥物交互作用**：共查得 100 筆，以下為部分重要項目。
  - 嚴重 (Major)：Alvimopan、Bupropion、Cisapride、Dexfenfluramine、Diethylpropion、Dolasetron、Dronabinol、Ephedrine、Fenfluramine
  - 中度 (Moderate)：Atropine、Bisacodyl、Cimetidine、Clarithromycin、Famotidine 等

香港仿單的警語與禁忌資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測完全來自 TxGNN 模型（深度學習）的計算，沒有臨床試驗、直接文獻或機轉連結支持（證據等級 L5）。
- Tramadol 只能症狀性止痛，無法改變此類遺傳性骨骼發育疾病的病程。
- 兒童使用鴉片類藥物另有安全疑慮。

**若要推進需要：**
- 取得香港仿單的警語與禁忌資料，完成基本安全性篩選。
- 補齊 Tramadol 的作用機轉資料。
- 若考慮疼痛管理用途，應另行評估 Tramadol 對這些罕見骨骼疾病的症狀緩解證據，而不是以疾病治療為目標。
- 在沒有新的直接證據前，不建議投入進一步開發資源。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效的單一成分許可證，皆為已上市狀態。」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tramadol Hydrochloride Extended-Release (tramadol hydrochloride) prescribing information, Trigen Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0bc7218-3fd0-4646-96f4-25355fc84aa9) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 44 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

