---
layout: default
title: Voxilaprevir
parent: 僅模型預測 (L5)
nav_order: 943
evidence_level: L5
indication_count: 10
monitor_inn: "VOXILAPREVIR"
predicted_indications: ["hepatitis B virus infection", "hepatitis E virus infection", "hepatitis, viral, animal", "hepatitis A virus infection", "Omsk hemorrhagic fever", "Kyasanur forest disease", "HIV infectious disease", "chronic hepatitis B virus infection", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome"]
last_modified_at: 2026-11-24
description: "Voxilaprevir：預測新適應症為B 型肝炎病毒感染 (Hepatitis B Virus Infection)（證據等級 L5）。原適應症：慢性 C 型肝炎病毒感染"
---

# Voxilaprevir
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## Voxilaprevir：從慢性 C 型肝炎到 B 型肝炎病毒感染
{: .text-alpha }

## 一句話總結

Voxilaprevir 是 C 型肝炎病毒（HCV）NS3/4A 蛋白酶抑制劑，知識圖譜記錄的原適應症為慢性 C 型肝炎病毒感染。
TxGNN 模型預測它可能對 **B 型肝炎病毒感染 (Hepatitis B Virus Infection)** 有效，
但目前**沒有任何針對 B 型肝炎的臨床試驗或研究**，證據僅停留在模型預測層級。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 慢性 C 型肝炎病毒感染（知識圖譜記錄；香港許可證未載明適應症文字） |
| 預測新適應症 | B 型肝炎病毒感染 (Hepatitis B Virus Infection) |
| TxGNN 預測分數 | 0.9984 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Voxilaprevir 作用機轉（非官方翻譯）：「C型肝炎病毒絲胺酸蛋白酶NS3/NS4A抑制劑」。英文原文："Hepatitis C virus serine protease, NS3/NS4A inhibitor"（[ChEMBL CHEMBL3707372 (voxilaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3707372)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Voxilaprevir 是 HCV NS3/4A 蛋白酶抑制劑，在 C 型肝炎中的角色已被廣泛研究，常與 sofosbuvir、velpatasvir 組成複方使用。

從機轉上看，這個預測的支持度很弱。B 型肝炎病毒不編碼 NS3/4A 類型的絲胺酸蛋白酶，而是依賴反轉錄酶／聚合酶與衣殼相關機制，因此與 voxilaprevir 的標靶沒有明確同源性。這個分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據。

已取得的文獻幾乎都在談 HCV 的再治療（如 DAA 治療失敗後使用 sofosbuvir/velpatasvir/voxilaprevir），僅在藥價比較、牙科感染標記等文章中附帶提到 B 型肝炎，沒有 B 型肝炎專屬的療效資料。因此，直接研究該疾病的證據並不存在，證據等級為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下文獻為檢索到的相關文獻，皆以 HCV 為主，並非直接研究 B 型肝炎的療效。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [35248212](https://pubmed.ncbi.nlm.nih.gov/35248212/) | 2022 | 單臂試驗（世代） | Lancet Gastroenterol Hepatol | 在盧安達，sofosbuvir-velpatasvir-voxilaprevir 用於先前 DAA 治療失敗的 HCV 再治療（僅 HCV） |
| [36535062](https://pubmed.ncbi.nlm.nih.gov/36535062/) | 2022 | 世代研究 | J Gastrointestin Liver Dis | 羅馬尼亞真實世界中，對 DAA 無反應的 1b 型 HCV 患者使用該複方的療效與安全性 |
| [31041789](https://pubmed.ncbi.nlm.nih.gov/31041789/) | 2019 | Review | Semin Liver Dis | DAA 治療失敗的 HCV 患者再治療策略 |
| [31114957](https://pubmed.ncbi.nlm.nih.gov/31114957/) | 2019 | Review | Clin Pharmacokinet | HCV 治療的藥動學與藥效學考量 |
| [29369303](https://pubmed.ncbi.nlm.nih.gov/29369303/) | 2018 | Review | AIDS Rev | 2017 國際病毒性肝炎大會報告，涵蓋 B 型與 C 型肝炎負擔與治療進展 |
| [40611935](https://pubmed.ncbi.nlm.nih.gov/40611935/) | 2025 | 世代研究 | J Clin Exp Hepatol | HCV 消除計畫中抗藥性相關替換與治療失敗的預測因子 |
| [30964552](https://pubmed.ncbi.nlm.nih.gov/30964552/) | 2019 | 其他 | Hepatology | HCV 蛋白酶抑制劑逃逸變異株的演化路徑 |
| [40414600](https://pubmed.ncbi.nlm.nih.gov/40414600/) | 2025 | 其他 | Ann Hepatol | 美國與其他高收入國家 B 型、C 型肝炎藥價比較（與療效無關） |
| [41570233](https://pubmed.ncbi.nlm.nih.gov/41570233/) | 2025 | 世代研究 | Vopr Virusol | 牙科就診者血源性感染標記盛行率（與藥物療效無關） |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65775 | VOSEVI TABLETS | 複方 | GILEAD SCIENCES HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-voxilaprevir-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Voxilaprevir 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | sofosbuvir; velpatasvir; voxilaprevir | 1 |
| 註冊證持有商 | GILEAD SCIENCES HONG KONG LIMITED | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-voxilaprevir-1 -->

## 細胞毒性

此藥為抗病毒藥物，不屬於抗腫瘤藥物，故省略本章節。

## 安全性考量

- **藥物交互作用**：共查得 19 項交互作用，其中屬 Major 等級者包括：
  - Rosuvastatin
  - Edoxaban
  - Cyclosporine
- 其餘多為 Moderate 等級，例如 Eluxadoline、Obeticholic acid、Cobicistat、Apixaban、Eltrombopag、Artesunate、Afatinib、Bosutinib、Cobimetinib、Ethinylestradiol、Idelalisib、Lapatinib、Lenvatinib、Olaparib、Pazopanib、Teriflunomide。

警語與禁忌症資料未取得，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- B 型肝炎沒有任何直接研究，證據等級為 L5。
- HBV 缺乏與 voxilaprevir 標靶相似的蛋白酶，機轉上缺乏支持，高分更可能來自網絡鄰近性。
- 其他排名較前的預測（如 A 型肝炎、HIV）所連結的試驗與文獻也都是在治療 HCV，並非直接驗證該疾病，因此同樣無法支持推進。

**若要推進需要：**
- 提出可信的 HBV 機轉假說，並進行體外抗 HBV 活性的前臨床驗證
- 取得 voxilaprevir 的作用機轉資料
- 取得香港仿單的警語、禁忌症與核准適應症文字，完成安全性篩選
- 在有前臨床訊號之前，不建議投入臨床試驗

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL3707372 (voxilaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3707372) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

