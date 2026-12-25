---
layout: default
title: Procaine Benzylpenicillin
parent: 僅模型預測 (L5)
nav_order: 734
evidence_level: L5
indication_count: 6
monitor_inn: "PROCAINE BENZYLPENICILLIN"
predicted_indications: ["bacterial arthritis", "middle ear disease", "otosalpingitis", "middle ear cholesterol granuloma", "epiglottitis", "urinary tract infection (disease)"]
last_modified_at: 2026-11-24
description: "Procaine Benzylpenicillin：預測新適應症為細菌性關節炎（證據等級 L5）。原適應症：知識圖譜記錄的關聯用途包括感染性中耳炎、鏈球菌感染、梅毒、心內膜炎等"
---

# Procaine Benzylpenicillin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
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

## Procaine Benzylpenicillin：從感染性中耳炎等細菌感染到細菌性關節炎
{: .text-alpha }

## 一句話總結

Procaine Benzylpenicillin（普魯卡因青黴素）是長效肌肉注射型青黴素，知識圖譜中記錄的原用途包括感染性中耳炎、鏈球菌感染、梅毒等細菌感染。
TxGNN 模型預測它可能對**細菌性關節炎 (Bacterial Arthritis)** 有效，但目前**沒有任何臨床試驗或直接相關文獻**支持，僅屬模型預測階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄的關聯用途包括感染性中耳炎、鏈球菌感染、梅毒、心內膜炎等（香港許可證未載明適應症文字） |
| 預測新適應症 | 細菌性關節炎 |
| TxGNN 預測分數 | 0.9989 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 penicillin g benzathine and penicillin g procaine（含 Procaine Benzylpenicillin 的複方） 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Penicillin G於微生物活躍增殖階段，對penicillin感受性微生物發揮殺菌作用。」英文原文："Penicillin G exerts a bactericidal action against penicillin-susceptible microorganisms during the stage of active multiplication."（[DailyMed: Bicillin C-R 900/300 (penicillin g benzathine and penicillin g procaine) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ba7b9199-4710-4189-a85d-77ed75befe4d)，版本日期 2026-07-21；查閱日期 2026-11-19）。青黴素類 β-內醯胺藥物一般透過抑制細菌細胞壁合成而殺菌，對鏈球菌及對藥物敏感的葡萄球菌有活性，而這些菌種正是化膿性關節炎的常見致病菌，因此在生物學上有其合理性。

不過，Procaine Benzylpenicillin 是肌肉注射的儲庫型劑型，血中濃度低且持續釋放。關節感染通常需要高劑量靜脈抗生素治療，這類劑型的血中濃度恐怕不足。TxGNN 分數雖高，但缺乏試驗與文獻佐證，且劑型與臨床需求之間有明顯落差。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無針對細菌性關節炎的相關文獻。

---

## 其他預測適應症（供參考）

以下預測同樣僅有模型分數，無臨床試驗佐證，證據等級皆為 L5，建議皆為 Hold。

| 排名 | 預測疾病 | TxGNN 分數 | 評語 |
|------|---------|-----------|------|
| 2 | 中耳疾病 | 0.9983 | 此分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據；與已記錄的感染性中耳炎高度重疊，並非真正的新用途；非感染性中耳疾病不會對抗菌藥有反應 |
| 3 | 耳咽管炎 (Otosalpingitis) | 0.9982 | 此分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病（如中耳炎）之間的相似性，並非生物學證據 |
| 4 | 中耳膽固醇肉芽腫 | 0.9977 | 屬非感染性異物反應，抗菌藥缺乏機轉依據，通常以手術引流處理 |
| 5 | 會厭炎 | 0.9974 | 致病菌含流感嗜血桿菌等，青黴素無法穩定涵蓋；屬呼吸道急症，需廣效靜脈抗生素，肌肉注射儲庫劑型不適用 |
| 6 | 泌尿道感染 | 0.9952 | 主要致病菌為革蘭氏陰性腸道菌，一般對青黴素不敏感；唯一檢索到的文獻（PMID 18955005，2009 年，世衛類世界各地的世代研究）為尼加拉瓜急診門診感染症與抗生素使用的描述性研究，並非此藥用於泌尿道感染的試驗，僅屬間接背景資訊 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-23022 | FATROMYCINE S INJECTABLE SUSP (VET) | 複方 | WAI LUNG HONG AGRIBUSINESS LTD | 有效 |

<!-- licenses:end -->

此許可證為複方製劑，品名帶有「VET」字樣，顯示可能為獸醫用產品，不應直接視為人用適應症的依據。

<!-- review:begin hk-lic-20261124d-procaine_benzylpenicillin-1 -->

> **查核更正（2026-11-24）**：原文為「此許可證為單一成分製劑，品名」。已更正：依衞生署藥物辦公室註冊名單的成分欄（activeIng，以「;」分隔），原句的單一成分／複方說法跟註冊名單不符（事實層原本以「;;」切成分，每張都算成單一成分；2026-11-24 起依本站成分欄切分）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124d-procaine_benzylpenicillin-1 -->

---

<!-- review:begin hk-lf-20261225-procaine_benzylpenicillin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Procaine Benzylpenicillin 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | benzathine benzylpenicillin; dihydrostreptomycin sulfate; procaine benzylpenicillin | 1 |
| 註冊證持有商 | WAI LUNG HONG AGRIBUSINESS LTD | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-procaine_benzylpenicillin-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單內容）：腎臟疾病、輸尿管積膿、困難梭狀芽孢桿菌結腸炎、新生兒壞死性腸炎、傳染性單核球增多症、慢性 Epstein-Barr 病毒感染症候群。

其餘警語、禁忌症與藥物交互作用資料目前缺乏，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測皆只有模型分數，沒有直接研究支持，證據等級為 L5。
- 細菌性關節炎通常需要高劑量靜脈治療，與肌肉注射儲庫劑型的藥動學特性不符；香港唯一許可證又疑似為獸醫用產品。

**若要推進需要：**
- 補充作用機轉與藥動學資料，評估關節腔內能否達到有效濃度
- 取得香港衛生署仿單的警語與禁忌資訊
- 檢索針對細菌性關節炎使用青黴素的臨床研究或治療指引
- 確認是否有人用劑型的許可證及其核准適應症

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Bicillin C-R 900/300 (penicillin g benzathine and penicillin g procaine) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ba7b9199-4710-4189-a85d-77ed75befe4d) |
| 2026-11-24 | 「此許可證為單一成分製劑，品名」→「此許可證為複方製劑，品名」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

