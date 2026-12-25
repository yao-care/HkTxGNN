---
layout: default
title: Regadenoson
parent: 僅模型預測 (L5)
nav_order: 762
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "REGADENOSON"
predicted_indications: ["anaphylaxis", "food-dependent exercise-induced anaphylaxis", "esotropia", "pseudoallergy"]
description: "Regadenoson：預測新適應症為過敏性休克 (anaphylaxis)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Regadenoson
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

## Regadenoson: 過敏性休克 (anaphylaxis)
{: .text-alpha }

## 一句話總結

Regadenoson 是選擇性 A2A 腺苷受體促效劑，臨床上用作放射性核素心肌灌注造影（MPI）的診斷用藥。
TxGNN 模型預測它可能對**過敏性休克 (Anaphylaxis)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測的假說。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 過敏性休克 (anaphylaxis) |
| TxGNN 預測分數 | 0.9985 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

其他預測的適應症包括：食物依賴性運動誘發過敏性休克（0.9974）、內斜視（0.9912）、假性過敏（0.9912）。這些同樣沒有任何臨床試驗或文獻支持。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Regadenoson 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Regadenoson是A 2A腺苷受體的低親和力促效劑（K i ≈ 1.3 µM），其對A 1腺苷受體的親和力至少低10倍（K i > 16.5 µM），而對A 2B及A 3腺苷受體的親和力微弱，甚至沒有。Regadenoson活化A 2A腺苷受體後，可引起冠狀動脈血管擴張，並增加冠狀動脈血流量（CBF）。」英文原文："Regadenoson is a low affinity agonist (K i ≈ 1.3 µM) for the A 2A adenosine receptor, with at least 10-fold lower affinity for the A 1 adenosine receptor (K i > 16.5 µM), and weak, if any, affinity for the A 2B and A 3 adenosine receptors. Activation of the A 2A adenosine receptor by regadenoson produces coronary vasodilation and increases coronary blood flow (CBF)."（[DailyMed: Lexiscan (regadenoson) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=057289f4-2e18-4c1e-bed4-6c1858e2ef16)，版本日期 2018-12-21；查閱日期 2026-11-19）。根據藥理資料，Regadenoson 是選擇性 A2A 腺苷受體促效劑，也與 A1、A2B、A3 受體有結合紀錄。臨床上它透過冠狀動脈血管擴張產生藥物負荷效果，用於心肌灌注造影。

理論上，A2A 訊號在前臨床模型中具有抗發炎作用，可抑制肥大細胞與免疫細胞活化，這是它與過敏性休克之間的潛在連結。

但這個連結並不穩固：
- 腺苷受體的作用高度依賴情境，A1、A2B、A3 受體反而可能促進肥大細胞脫顆粒與支氣管收縮。
- Regadenoson 的血管擴張與降血壓效應，可能加重過敏性休克的血流動力學不穩定。
- 0.9985 的分數僅是計算預測，沒有任何試驗或文獻佐證。

其餘預測中，食物依賴性運動誘發過敏性休克與假性過敏的理由相同；前者分數可能只是反映 TxGNN 模型（深度學習）學到的、與過敏性休克相近疾病之間的相似性，並非生物學證據。內斜視則看不出合理的機轉關聯，其高分同樣來自 TxGNN 模型（深度學習），可能只是反映模型學到的疾病間相似性，並非生物學證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66576 | RAPISCAN SOLUTION FOR INJECTION 400MCG/5ML | 單一成分 | GE MEDICAL SYSTEMS HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

製造商：GE Medical Systems Hong Kong Limited。

<!-- review:begin hk-lf-20261225-regadenoson-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Regadenoson 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | regadenoson | 1 |
| 註冊證持有商 | GE MEDICAL SYSTEMS HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-regadenoson-1 -->

## 安全性考量

- **知識圖譜標示的潛在禁忌疾病**（來自藥物-疾病關係資料，並非仿單原文，需以仿單核對）：
  - 心血管：房室傳導阻滯、病竇症候群、主動脈瓣狹窄、二尖瓣狹窄、冠狀動脈疾病、低血壓、高血壓、心包膜炎、心包積液、頸動脈狹窄或血栓、短暫性腦缺血發作、椎基底動脈循環不足
  - 呼吸道：氣喘（含內因性與過敏性）、慢性阻塞性肺病、支氣管疾病
  - 神經：癲癇、自律神經系統疾病、霍納氏症候群
- **藥物交互作用**（共 10 筆，其中 6 筆為中度）：
  - 咖啡因、Dipyridamole、Dyphylline、Theophylline、Aminophylline、Oxtriphylline。
  - 甲基黃嘌呤類（咖啡因、茶鹼類）為腺苷受體拮抗劑，可能減弱 Regadenoson 的效果。Dipyridamole 會增強內源性腺苷作用。
- 另有受體交互作用紀錄：A1、A2A、A2B、A3 腺苷受體。

與預測適應症相關的特別提醒：氣喘、低血壓與房室傳導阻滯都被列為潛在禁忌，而這些正是過敏性休克常見的併發狀況。這使得用於該適應症的風險效益比很不利。

仿單的警語與禁忌症資料尚未取得，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 四個預測適應症都只有模型分數，沒有臨床試驗或文獻，證據等級為 L5。
- 機轉上的支持薄弱且互相矛盾：A2A 的抗發炎作用被其他腺苷受體的促過敏作用與血管擴張、降血壓效應抵消，安全性疑慮反而更大。

**若要推進需要：**
- 取得香港仿單的警語與禁忌症，完成安全性篩選。
- 補充詳細的作用機轉資料（MOA）。
- 進行系統性文獻回顧，尤其是 A2A 促效劑於肥大細胞與過敏模型的前臨床證據。
- 若前臨床證據支持，再評估給藥途徑與劑量是否適合（目前為診斷用靜脈注射，單次使用）。
- 對內斜視的預測，建議不再優先投入資源。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lexiscan (regadenoson) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=057289f4-2e18-4c1e-bed4-6c1858e2ef16) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

