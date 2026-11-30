# 午盘模拟研究触发 / Paper lunch research

在此 fork 的 Actions 页核对是否有重新启用工作流的提示。仓库允许使用 Actions、单个工作流状态为 `active` 时，fork 仍可能处于停用状态。恢复后应在运行列表核对实际产生的事件。

工作日北京时间 13:45 主触发，13:52 原生备用。2026-12-01 至 12-04 的试行另接受仓库所有者从当前 `main` 创建的一次性 `dsa-paper-b/YYYY-MM-DD-<32位小写十六进制数>` 分支。云端仅在当日 13:52 至 13:57 前接受该事件的首次运行，保留交易日检查。已有合格午盘产物时跳过重复分析。14:25 为研究截止。下游核对自然时钟申请、提交 SHA、运行编号和归档摘要。盘外探针和手动运行不计入验收。

On this fork, check the signed-in Actions page for the fork-wide re-enable notice even when the workflow API says `active`. The weekday schedules run at 13:45 and 13:52 Beijing time. During the December 1–4 paper trial, an independent scheduler may request a fallback using a dated branch at the current main commit. The gate verifies the owner, source, date and time, and checks for an earlier lunch artifact. Off-hours checks and manual runs are excluded from trading acceptance.
