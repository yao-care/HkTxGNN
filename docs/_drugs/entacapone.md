---
layout: default
title: Entacapone
parent: 僅模型預測 (L5)
nav_order: 322
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "ENTACAPONE"
predicted_indications: ["PLA2G6-associated neurodegeneration", "Rasmussen subacute encephalitis", "myelitis", "paralysis agitans, juvenile, of Hunt", "transaldolase deficiency", "lethal infantile mitochondrial myopathy", "Lewy body dementia", "fructose-1,6-bisphosphatase deficiency", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "progressive supranuclear palsy-corticobasal syndrome"]
description: "Entacapone：預測新適應症為PLA2G6 相關神經退化症 (PLA2G6-associated neurodegeneration)（證據等級 L5）。香港藥劑製品註冊：10 張（有效 10 張）"
---

# Entacapone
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

## Entacapone: PLA2G6 相關神經退化症 (PLA2G6-associated neurodegeneration)
{: .text-alpha }

## 一句話總結

Entacapone 是 COMT 抑制劑，原本用於帕金森氏症及相關類帕金森症候群，通常搭配 levodopa 使用。
TxGNN 模型預測它可能對 **PLA2G6 相關神經退化症 (PLA2G6-associated neurodegeneration)** 有效。
目前對此適應症**沒有任何臨床試驗或文獻**支持，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | PLA2G6 相關神經退化症 (PLA2G6-associated neurodegeneration) |
| TxGNN 預測分數 | 0.9976 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 10 張／共 10 張） |
| 許可證數 | 10 張（有效 10 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Entacapone 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Entacapone是一種選擇性且可逆的COMT抑制劑。在哺乳動物中，COMT分布於各器官，其中以肝臟及腎臟的活性最高。COMT亦存在於心臟、肺、平滑肌及骨骼肌、腸道、生殖器官、各種腺體、脂肪組織、皮膚、血球及神經組織中，尤其是神經膠細胞。」英文原文："Entacapone is a selective and reversible inhibitor of COMT. In mammals, COMT is distributed throughout various organs with the highest activities in the liver and kidney. COMT also occurs in the heart, lung, smooth and skeletal muscles, intestinal tract, reproductive organs, various glands, adipose tissue, skin, blood cells, and neuronal tissues, especially in glial cells."（[DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd)，版本日期 2026-02-16；查閱日期 2026-11-19）。Entacapone 屬於 COMT（兒茶酚-O-甲基轉移酶）抑制劑，臨床上用來延長 levodopa 的作用時間，其在帕金森氏症的角色已相當確立。

PLA2G6 相關神經退化症的臨床表現可包含肌張力異常合併類帕金森症狀，因此理論上 COMT 抑制劑作為 levodopa 的輔助治療是可以想像的。但這個推論屬於推測，並無任何疾病專屬的臨床資料支持。此分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據。

### 其他預測適應症概覽

排名前 10 的預測中，多數同樣缺乏證據：

| 排名 | 預測適應症 | 分數 | 證據等級 | 評估 |
|------|-----------|------|---------|------|
| 2 | Rasmussen 亞急性腦炎 | 0.9973 | L5 | 免疫媒介性疾病，無明確機轉關聯 |
| 3 | 脊髓炎 | 0.9963 | L5 | 無合理機轉 |
| 4 | 青少年帕金森氏症 (Hunt 型) | 0.9960 | L5 | 機轉合理，但與現有適應症高度重疊，新穎性有限 |
| 5 | 轉醛醇酶缺乏症 | 0.9943 | L5 | 無機轉關聯 |
| 6 | 致死性嬰兒粒線體肌病 | 0.9928 | L5 | 無機轉關聯，且有安全與可行性疑慮 |
| 7 | 路易氏體失智症 | 0.9925 | L5 | 僅有間接證據（見下方） |
| 8 | 果糖-1,6-二磷酸酶缺乏症 | 0.9922 | L5 | 無機轉關聯 |
| 9 | 多小腦回畸形合併小腦發育不全及關節攣縮 | 0.9906 | L5 | 無合理機轉 |
| 10 | 進行性核上麻痺-皮質基底症候群 | 0.9904 | L5 | 間接可能，預期效益有限 |

## 臨床試驗證據

目前無相關臨床試驗登記（針對 PLA2G6 相關神經退化症）。

補充：在其他預測適應症中，僅下列兩項有關聯試驗，但均與 entacapone 療效無直接關係：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT04246437](https://clinicaltrials.gov/study/NCT04246437) | Phase 1 | 招募中 | 40 | 自主神經衰竭患者的 [18F]F-DOPA 影像研究（路易氏體失智症項下），屬診斷影像，並非 entacapone 療效試驗 |
| [NCT02994719](https://clinicaltrials.gov/study/NCT02994719) | N/A | 進行中（不再招募） | 120 | 神經疾病步態模式分析（進行性核上麻痺-皮質基底症候群項下），為觀察性研究，未測試 entacapone |

## 文獻證據

目前無相關文獻（針對 PLA2G6 相關神經退化症）。

補充：路易氏體失智症項下有兩篇前臨床文獻，僅提供間接的機轉參考：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [23913715](https://pubmed.ncbi.nlm.nih.gov/23913715/) | 2013 | 體外研究 | J Neurosci Res | 檢視多種抗帕金森藥物對 β-類澱粉蛋白與 α-突觸核蛋白寡聚體形成的影響 |
| [39259788](https://pubmed.ncbi.nlm.nih.gov/39259788/) | 2024 | 前臨床（iPSC 類器官） | Science Advances | 以 SNCA 三倍體 iPSC 衍生皮質類器官建立路易氏體疾病模型並篩選治療藥物；依標題未見直接測試 entacapone |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64723 | ENPON TABLETS 200MG | 單一成分 | CHEMILLENNIUM INTERNATIONAL (HK) LIMITED | 有效 |
| HK-44960 | COMTAN TAB 200MG | 單一成分 | LOTUS PHARMACEUTICAL HK LIMITED | 有效 |
| HK-66936 | LEVODOPA/CARBIDOPA/ENTACAPONE TEVA TABLETS 100MG/25MG/200MG | 複方 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-66937 | LEVODOPA/CARBIDOPA/ENTACAPONE TEVA TABLETS 200MG/50MG/200MG | 複方 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-52081 | STALEVO 100/25/200MG TAB | 複方 | LOTUS PHARMACEUTICAL HK LIMITED | 有效 |

上表列出其中 5 張（共 10 張）。

<!-- licenses:end -->

上表未列的許可證另包含 STALEVO 其他規格及多家廠牌的 levodopa/carbidopa/entacapone 製劑。

<!-- review:begin hk-lic-20261201s-entacapone-1 -->

> **查核更正（2026-12-01）**：原文為「另有 5 張有效許可證（共 10 張，皆為有效狀態），包含 STALEVO 其他規格及多家廠牌的 levodopa/carbidopa/entacapone 製劑。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-entacapone-1 -->

<!-- review:begin hk-lf-20261225-entacapone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Entacapone 在資料中有 10 項註冊，其中 10 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | carbidopa; entacapone; levodopa | 8 |
| 有效成分組合（註冊名單原文） | entacapone | 2 |
| 註冊證持有商 | LOTUS PHARMACEUTICAL HK LIMITED | 4 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 3 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 2 |
| 註冊證持有商 | CHEMILLENNIUM INTERNATIONAL (HK) LIMITED | 1 |
| 製劑類別 | 複方 | 8 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 10 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-entacapone-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病（非仿單文字）**：多重系統萎縮、姿勢性姿態心搏過速症候群、姿勢性低血壓、藥物誘發異動症、癲癇、胃潰瘍／消化性潰瘍、焦慮症、精神疾病（含思覺失調類）、腎臟疾病、肝臟疾病、膽囊疾病、開角型及閉角型青光眼、糖尿病及酮酸中毒、黑色素瘤、心肌梗塞、冠狀動脈血栓、血紅素病變、腹瀉性疾病、心臟猝死、心臟傳導疾病等。
- **藥物交互作用**：共查得 82 筆，下列為部分例子。
  - 中度：epinephrine（含眼用與外用）、morphine（含脂質體）、dronabinol、opium、nabilone、metoclopramide、iron
  - 等級未明：pantoprazole、omeprazole、lansoprazole、doxycycline、metformin、atropine、lactulose、prednisone、simvastatin、potassium chloride

香港仿單的警語與禁忌尚未取得，詳細資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 首位預測（PLA2G6 相關神經退化症）僅有模型分數，無任何試驗或文獻，屬 L5 證據，機轉關聯僅為推測。
- 香港仿單安全性資料與原始作用機轉皆缺漏，無法進行安全性篩選。

**若要推進需要：**
- 補齊香港仿單的警語與禁忌症，並取得 DrugBank 的作用機轉資料
- 針對 PLA2G6 相關神經退化症進行系統性文獻回顧，尤其是 levodopa 反應性與 COMT 抑制劑的病例報告
- 評估該疾病族群的 levodopa 反應性與安全性（含知識圖譜標示的禁忌疾病）
- 若要選擇更具可行性的方向，可優先考慮「青少年帕金森氏症（Hunt 型）」（需確認與現有適應症的重疊程度），或將「路易氏體失智症」列為研究問題，先累積直接的臨床證據

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd) |
| 2026-12-01 | 「另有 5 張有效（共 10 張，皆有效）」→「上表未列的另包含…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 10 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

