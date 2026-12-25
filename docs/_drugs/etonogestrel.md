---
layout: default
title: Etonogestrel
parent: 僅模型預測 (L5)
nav_order: 352
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Etonogestrel：預測新適應症為閉經 (Amenorrhea)（證據等級 L5）。原適應症：香港許可證未登載適應症文字（依其劑型與藥理類別，一般為避孕）"
monitor_inn: "ETONOGESTREL"
predicted_indications: ["amenorrhea (disease)", "breast fibrocystic disease", "blunt duct adenosis of breast", "apocrine adenosis of breast", "benign mammary dysplasia"]
---

# Etonogestrel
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

## Etonogestrel：從避孕到閉經（Amenorrhea）
{: .text-alpha }

## 一句話總結

Etonogestrel 是一種黃體素（progestin），以皮下植入劑形式用於避孕（香港已有 IMPLANON NXT 上市）。
TxGNN 模型預測它可能對**閉經 (amenorrhea)** 有效，但目前**沒有相關臨床試驗**，僅有 **1 篇文獻**，且該文獻與本藥及閉經無關，因此實質上只有模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未登載適應症文字（依其劑型與藥理類別，一般為避孕） |
| 預測新適應症 | 閉經 (Amenorrhea) |
| TxGNN 預測分數 | 0.9984 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Etonogestrel 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「NEXPLANON 的避孕作用係藉由抑制排卵、增加子宮頸黏液黏稠度及改變子宮內膜而達成。」英文原文："The contraceptive effect of NEXPLANON is achieved by suppression of ovulation, increased viscosity of the cervical mucus, and alterations in the endometrium."（[DailyMed: Nexplanon (etonogestrel) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=487f8a62-e142-457c-97cc-2e398fde7594)，版本日期 2026-05-28；查閱日期 2026-11-19）。根據已知資訊，etonogestrel 是黃體素類藥物，可抑制排卵並使子宮內膜變薄。

需要特別注意：閉經是此植入劑已知的**藥理副作用**（黃體素暴露的藥效學結果），並不是治療目標。TxGNN 的高分很可能反映「藥物類別與月經改變」之間的關聯，而非真正的再利用證據。若要說有潛在價值，較合理的方向是處理異常或大量出血，而非「治療閉經」本身。

本次預測的其他候選為乳房纖維囊腫病（0.9961）、鈍性導管腺病（0.9929）、大汗腺腺病（0.9929）及良性乳腺發育不良（0.9921）。這些分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病間學到的相似性，並非生物學證據。這些適應症同樣沒有臨床試驗或文獻支持。乳房疼痛本身是此植入劑已知的不良反應，反而不利於這類適應症。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [33430924](https://pubmed.ncbi.nlm.nih.gov/33430924/) | 2021 | RCT 研究計畫書（無關） | Trials | BIO101 用於預防 COVID-19 肺炎患者呼吸惡化的試驗計畫，與 etonogestrel 及閉經皆無關 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68214 | IMPLANON NXT IMPLANT 68MG | 單一成分 | ORGANON HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-etonogestrel-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Etonogestrel 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | etonogestrel | 1 |
| 註冊證持有商 | ORGANON HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-etonogestrel-1 -->

## 安全性考量

- **知識圖譜標示的相關疾病（非仿單內容）**：TxGNN 知識圖譜顯示 etonogestrel 與下列疾病存在禁忌關聯，包括高血壓、癲癇、焦慮與神經症、紫質症、腎臟疾病、肝臟疾病、膽囊疾病、系統性紅斑狼瘡、氣喘、糖尿病（含酮酸中毒）、高三酸甘油脂血症與高脂血症、女性乳癌、血栓性靜脈炎、偏頭痛、冠狀動脈疾病及肥胖。這些僅供參考，實際禁忌請以仿單為準。
- **藥物交互作用**：資料庫共記錄 100 筆交互作用，列出的皆為中度。主要包括：
  - 降血糖藥物：acarbose、metformin、glimepiride、chlorpropamide、alogliptin、saxagliptin、canagliflozin、dapagliflozin、empagliflozin、albiglutide、dulaglutide、semaglutide，以及多種胰島素（aspart、degludec、detemir、glargine、glulisine）
  - 其他：aprepitant、clarithromycin、linaclotide

仿單的警語與禁忌資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症都只有模型預測（L5），沒有臨床試驗，唯一的文獻也與本藥無關。
- 閉經是此藥的預期副作用而非治療目標，乳房相關預測則與已知的乳房疼痛不良反應相抵觸。

**若要推進需要：**
- 取得香港衛生署的仿單，確認警語、禁忌與核准適應症
- 補充 DrugBank 的作用機轉資料
- 重新界定臨床問題（例如以植入劑相關異常出血的管理取代「治療閉經」），並進行針對性文獻檢索
- 針對乳房良性病變，需有前臨床或臨床研究佐證後才考慮重新評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Nexplanon (etonogestrel) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=487f8a62-e142-457c-97cc-2e398fde7594) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

