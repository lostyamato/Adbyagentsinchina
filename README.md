# 夜巴塞 YE·BCN

从 [SexoMercadoBCN](https://www.sexomercadobcn.com) 公开帖生成的中文摘要站。

## 做什么

1. 抓取论坛公开分栏主题列表  
2. 抽样阅读帖子并写编辑摘要  
3. 翻译成中文，去掉电话等联系方式  
4. 用静态站 `site/` 展示

## 本地预览

```bash
python3 -m http.server 8080 --directory /workspace
```

打开 <http://localhost:8080/site/>（需确认已满 18 岁）。

## 重新抓取索引

```bash
python3 scripts/fetch_threads.py
```

输出：`data/raw_threads_index.json`  
人工摘要：`data/summaries.json`（同步到 `site/data.js`）

## 声明

成人内容摘要，非正式镜像，不提供约见撮合。原站规则与年龄限制仍适用。
