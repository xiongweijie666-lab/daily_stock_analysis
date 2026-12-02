# 午盘模拟研究触发 / Paper lunch research

在此 fork 的 Actions 页核对是否有重新启用工作流的提示。仓库允许使用 Actions、单个工作流状态为 `active` 时，fork 仍可能处于停用状态。恢复后应在运行列表核对实际产生的事件。

常规工作日主时点为北京时间 13:45、备用 13:52。2026 年 12 月 2–4 日提前至 13:35 和 13:42，12 月 7 日恢复常规时点。2026-12-01 至 12-04 的试行另接受仓库所有者从当前 `main` 创建的一次性 `dsa-paper-b/YYYY-MM-DD-<32位小写十六进制数>` 分支。云端从当日备用时点起接受该事件的首次运行，五分钟后关闭，保留交易日检查。已有合格午盘产物时跳过重复分析。14:25 为研究截止。下游核对自然时钟申请、提交 SHA、运行编号和归档摘要。盘外探针和手动运行不计入验收。

On this fork, check the signed-in Actions page for the fork-wide re-enable notice even when the workflow API says `active`. The regular weekday schedules run at 13:45 and 13:52 Beijing time. December 2–4, 2026 use 13:35 and 13:42, with five minutes to create the backup branch. During the December 1–4 paper trial, an independent scheduler may request a fallback using a dated branch at the current main commit. The gate verifies the owner, source, date and time, and checks for an earlier lunch artifact. Off-hours checks and manual runs are excluded from trading acceptance.

正式归档 `analysis-reports-N` 与同趟的 `paper-stock-report-YYYY-MM-DD-N` 回执齐全才跳过备用分析。回执记录当日股票报告的 SHA-256。仅含日志或大盘综述的归档保持可查，备用时钟可继续分析。

The fallback skips analysis only when the successful run has both its report archive and its dated stock-report receipt. A logs-only archive leaves the fallback eligible.

午盘任务优先使用 Actions 中已配置的 B_DEEPSEEK_API_KEY，否则使用仓库现有模型。首次分析后若不足两只且发生模型额度错误，每只最多补试一次。北京时间 14:00 停止补试并保留已有评分。归档中 paper_lunch_coverage_YYYYMMDD.json 记录送评、已评分和缺失代码。

The lunch workflow uses the dedicated DeepSeek secret when configured. Quota failures may be retried once per missing stock until two ratings are available or 14:00 Beijing. The archive records the eligible, rated and missing stock codes.
