# zzchew 翻译交接

已收录 https://spin-spin.com/zzchew 的62条公开已回答问答，目前仅展示韩文原文。

编辑 archives/zzchew.json，按每条稳定的 id 填写 questionZh 和 answerZh。question、answer、createdAt、images 保留原值。翻译完成后，将顶层 translationStatus 改为 translated，并更新 sources.json 中该账号的 translatedAnswerCount 为62及 translationStatus。

运行 python scripts/build_account_bundle.py zzchew 生成 accounts-zzchew.js。此文件在 accounts.js 后加载，仅补充 zzchew。修改 JSON 后需重新生成该文件才能反映在网页中。

archives/zzchew.md 提供带ID和时间的原文。完成翻译后可同步更新 Markdown 下载。其他账号已有 Muse 修正的译文，更新以仓库最新内容为准。
