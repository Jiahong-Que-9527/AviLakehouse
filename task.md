# ALH v0.1 Bootstrap — Task Breakdown

> 本文件根据 [`ALH_bootstrap_spec.md`](ALH_bootstrap_spec.md) 拆分而来。
> Code agent 每完成一项请把 `[ ]` 改为 `[x]`。
> **严禁** 引入 spec §1 排除清单中的任何工具（Spark / dbt / dlt / MinIO / Trino / Kafka / MLflow / K8s / Airbyte / Fivetran 等）。

---

## 全局红线（每一步执行前都要复核）

- [x] 已通读 [`ALH_bootstrap_spec.md`](ALH_bootstrap_spec.md) 全文，理解 §1 锁定技术栈与排除清单
- [x] 已确认 Non-Goals (§2)：不引入真实数据、不建完整 dashboard、不固定依赖精确版本（用 `>=X.Y`）、不创建第二个 Dagster code location
- [x] 当前工作目录：`/root/Workspace/My-Lakehouse/AviLakehouse`
- [x] **不得**在任何文件中出现：FRA-UAS、Avistics、Benjamin Bierwirth、Bernardo、或任何机构名
- [x] **不得**使用任何机构邮箱；git config 仅使用用户提供的个人邮箱
- [x] 所有 commit 必须使用 Phase 0 配置的个人身份

---

## Phase 0 — IP Firewall（必须最先完成）

### 0.1 初始化仓库
- [x] 在工作目录中执行 `git init -b main`（注：当前目录已存在 spec 文件，**不要**再新建 `aviation-lakehouse/` 子目录；直接在当前目录 init）
- [x] 验证 `git status` 工作正常

### 0.2 ⚠️ MANDATORY PAUSE POINT — 获取个人邮箱
- [x] **暂停执行**，向用户询问 `PERSONAL_EMAIL` 的值
- [x] **绝不**猜测、复用、或使用任何机构 / 默认邮箱
- [x] 收到邮箱后再继续

### 0.3 配置 git 身份
- [x] `git config user.name "Jiahong Que"`
- [x] `git config user.email "<用户提供的个人邮箱>"`
- [x] `git config --get user.name` 输出 `Jiahong Que`
- [x] `git config --get user.email` 输出用户提供的邮箱

### 0.4 创建 `INDEPENDENCE.md`
- [x] 在仓库根目录创建 [`INDEPENDENCE.md`](INDEPENDENCE.md)
- [x] 内容严格使用 spec §3.3 的逐字内容（不得改写、不得增减段落）
- [x] 文件中确认包含 "Authorship" / "Data Sources" / "Independence Boundary" / "Contact" 四个章节

### 0.5 第一次提交
- [x] `git add INDEPENDENCE.md`
- [x] `git commit -m "chore: declare project independence and authorship boundary"`
- [x] `git log --pretty=fuller` 显示第一条 commit 的 Author 与 Commit 都是个人姓名 + 个人邮箱
- [ ] 第一条 commit 中**只**包含 `INDEPENDENCE.md`（注：因现有 initial commit 含 spec/task 文件，此项以 Phase 0 commit 只含 INDEPENDENCE.md 为准，已满足）

---

## Phase 1 — Repo Structure & Dependencies

### 1.1 创建目录结构（spec §4.1）
- [ ] `alh/__init__.py`
- [ ] `alh/cli.py`（占位，内容在 Phase 5 填充）
- [ ] `alh/config/`（空目录暂用 `.gitkeep`，Phase 5 填充 yaml）
- [ ] `alh/assets/__init__.py`
- [ ] `alh/assets/bronze/__init__.py`
- [ ] `alh/assets/silver/__init__.py`
- [ ] `alh/assets/gold/__init__.py`
- [ ] `alh/resources/__init__.py`
- [ ] `alh/ingest/__init__.py`
- [ ] `alh/transform/__init__.py`
- [ ] `alh/checks/__init__.py`
- [ ] `alh/utils/__init__.py`
- [ ] `dagster_alh/__init__.py`（占位，Phase 3 填充）
- [ ] `dashboards/`（含 `.gitkeep`，Phase 5 填充 streamlit_app.py）
- [ ] `notebooks/`（含 `.gitkeep`）
- [ ] `industry-notes/`（含 `.gitkeep`，Phase 5 填充 README.md）
- [ ] `infra/seaweedfs/`（Phase 2 填充）
- [ ] `docs/adr/`（Phase 5 填充 7 个 ADR）
- [ ] `scripts/`（Phase 4 填充 smoke_test.py）
- [ ] `tests/`（含 `.gitkeep`）

### 1.2 创建 [`pyproject.toml`](pyproject.toml)
- [ ] 严格按 spec §4.2 写入
- [ ] 确认依赖均使用 `>=` 区间（非精确版本）
- [ ] 包含 `[project.scripts]` 定义 `alh = "alh.cli:app"`
- [ ] 包含 `[tool.dagster] module_name = "dagster_alh"`
- [ ] `[tool.hatch.build.targets.wheel] packages = ["alh", "dagster_alh"]`

### 1.3 创建 [`.gitignore`](.gitignore)
- [ ] 严格按 spec §4.3 写入
- [ ] 包含 `.dagster/` / `tmp_dagster_home_*/`
- [ ] 包含 `seaweedfs-data/` / `postgres-data/`
- [ ] 包含 `data/` / `*.parquet`

### 1.4 创建 [`.env.example`](.env.example)
- [ ] 严格按 spec §4.4 写入
- [ ] 包含 SeaweedFS S3 端点变量
- [ ] 包含 Postgres 变量
- [ ] 包含 `ALH_BUCKET=alh-lake`

### 1.5 创建 [`README.md`](README.md)
- [ ] 严格按 spec §4.5 写入
- [ ] Stack 表格完整
- [ ] 包含到 `docs/adr/` 与 `INDEPENDENCE.md` 的链接
- [ ] 包含 Quickstart 五步说明

### 1.6 Commit
- [ ] `git add .`
- [ ] `git commit -m "feat: initialize repo structure and Python project metadata"`
- [ ] commit 作者为个人邮箱（`git log` 确认）

---

## Phase 2 — Infrastructure (docker-compose)

### 2.1 创建 [`infra/docker-compose.yml`](infra/docker-compose.yml)
- [ ] 严格按 spec §5.1 写入
- [ ] `seaweedfs` 服务使用 `chrislusf/seaweedfs:3.80`
- [ ] 暴露端口 9333 / 8080 / 8888 / 8333
- [ ] 挂载 `../seaweedfs-data:/data` 与 `s3_config.json`（只读）
- [ ] 包含 SeaweedFS healthcheck（`wget` 探测 `/cluster/status`）
- [ ] `postgres` 服务使用 `postgres:16-alpine`，端口 5432
- [ ] Postgres 使用 `${DAGSTER_POSTGRES_*}` 环境变量，带默认值
- [ ] 包含 Postgres healthcheck（`pg_isready`）

### 2.2 创建 [`infra/seaweedfs/s3_config.json`](infra/seaweedfs/s3_config.json)
- [ ] 严格按 spec §5.2 写入
- [ ] identity name 为 `alh_dev`
- [ ] accessKey / secretKey 与 `.env.example` 中一致
- [ ] actions 包含 `["Admin", "Read", "Write", "List", "Tagging"]`

### 2.3 验证 infra
- [ ] `docker compose -f infra/docker-compose.yml up -d` 成功
- [ ] `sleep 10` 后 `docker compose -f infra/docker-compose.yml ps` 显示两个服务都 `healthy`
- [ ] 如失败，**不要**降级为 MinIO 或修改技术选型；排查 docker / 端口冲突

### 2.4 Commit
- [ ] `git add infra/`
- [ ] `git commit -m "feat: add SeaweedFS and Postgres docker-compose infrastructure"`

---

## Phase 3 — Dagster Project Skeleton

### 3.1 [`alh/resources/s3_resource.py`](alh/resources/s3_resource.py)
- [ ] 严格按 spec §6.1 写入
- [ ] `class SeaweedS3Resource(ConfigurableResource)` 含 5 个 Field（endpoint_url / access_key / secret_key / region / bucket）
- [ ] 每个 Field 用 `default_factory=lambda: os.getenv(...)` 读环境变量并带 fallback
- [ ] `storage_options()` 返回 dict，包含 `AWS_ALLOW_HTTP=true` 与 `AWS_S3_ALLOW_UNSAFE_RENAME=true`
- [ ] `table_uri(layer, table)` 返回 `s3://{bucket}/{layer}/{table}`
- [ ] 文件末尾导出 `s3_resource = SeaweedS3Resource()`

### 3.2 [`alh/resources/delta_resource.py`](alh/resources/delta_resource.py)
- [ ] 严格按 spec §6.2 写入
- [ ] `DeltaResource.write(df, layer, table, s3, mode="append")` 调用 `df.write_delta(uri, mode, storage_options)`
- [ ] `DeltaResource.read(layer, table, s3)` 调用 `pl.read_delta(uri, storage_options)`
- [ ] 文件末尾导出 `delta_resource = DeltaResource()`

### 3.3 [`alh/resources/duckdb_resource.py`](alh/resources/duckdb_resource.py)
- [ ] 严格按 spec §6.3 写入
- [ ] `get_connection()` 返回 `duckdb.connect(":memory:")` 且 INSTALL/LOAD 了 `delta` 与 `httpfs` 扩展
- [ ] 文件末尾导出 `duckdb_resource = DuckDBResource()`

### 3.4 [`alh/assets/bronze/opensky_assets.py`](alh/assets/bronze/opensky_assets.py)
- [ ] 严格按 spec §6.4 写入
- [ ] `@asset(group_name="bronze", description=...)` 装饰器正确
- [ ] 函数签名接收 `context, s3: SeaweedS3Resource, delta: DeltaResource`
- [ ] 写入 6 列的 placeholder Polars DataFrame（icao24/callsign/timestamp/latitude/longitude/altitude_m）
- [ ] 使用 `mode="overwrite"` 写入 `bronze.opensky_adsb_events`
- [ ] 通过 `context.add_output_metadata` 上报 `table_uri / row_count / status`

### 3.5 [`alh/assets/silver/flight_movement_assets.py`](alh/assets/silver/flight_movement_assets.py)
- [ ] 严格按 spec §6.5 写入
- [ ] `@asset(deps=["bronze_opensky_adsb_events"], ...)` 声明依赖
- [ ] 读取 bronze 表 → `select` 5 列（含 `callsign.str.strip_chars()`）→ 写入 `silver.flight_movements`，mode=overwrite
- [ ] 上报元数据

### 3.6 [`alh/assets/gold/airport_ops_kpi_assets.py`](alh/assets/gold/airport_ops_kpi_assets.py)
- [ ] 严格按 spec §6.6 写入
- [ ] `@asset(deps=["silver_flight_movements"], ...)` 声明依赖
- [ ] 读取 silver → `group_by("icao24").agg(...)` 产出 first_seen / last_seen / observation_count → 写入 `gold.airport_ops_kpis`
- [ ] 上报元数据

### 3.7 [`dagster_alh/__init__.py`](dagster_alh/__init__.py)
- [ ] 严格按 spec §6.7 写入
- [ ] 通过 `load_assets_from_modules([...])` 加载三个 asset 模块
- [ ] `Definitions(assets=..., resources={"s3":..., "delta":..., "duckdb":...})`
- [ ] **只有一个 Definitions 对象**（spec Non-Goal #9：只能一个 code location）

### 3.8 静态验证
- [ ] `pip install -e ".[dev]"` 成功
- [ ] `python -c "from dagster_alh import defs; print(len(defs.get_asset_graph().all_asset_keys))"` 输出 `3`
- [ ] `python -c "import alh; import dagster_alh"` 无报错

### 3.9 Commit
- [ ] `git add alh/ dagster_alh/`
- [ ] `git commit -m "feat: scaffold Dagster project with SeaweedFS, Delta, and DuckDB resources"`

---

## Phase 4 — Smoke Test (E2E validation)

### 4.1 创建 [`scripts/smoke_test.py`](scripts/smoke_test.py)
- [ ] 严格按 spec §7.1 写入
- [ ] 包含 `ensure_bucket()`：用 boto3 列桶 → 不存在则创建
- [ ] 包含 `write_read_delta()`：Polars write/read round-trip，assert 3 行
- [ ] 包含 `query_with_duckdb()`：DuckDB INSTALL/LOAD delta+httpfs，SET s3_endpoint 等参数，`SELECT COUNT(*) FROM delta_scan(...)`，assert = 3
- [ ] `main()` 三步全 OK 后打印 `[SUCCESS] ALH v0.1 smoke test passed.`
- [ ] 失败时打印 `[FAILED]` 到 stderr 并返回 1

### 4.2 端到端运行 smoke test
- [ ] 确认 `docker compose -f infra/docker-compose.yml ps` 显示 healthy
- [ ] 加载环境变量：`set -a; source .env.example; set +a`（或显式 export）
- [ ] `pip install -e ".[dev]"` 已完成
- [ ] `python scripts/smoke_test.py` 输出三个 `[OK]` 后以 `[SUCCESS]` 结束，退出码 0
- [ ] 若失败：检查 SeaweedFS S3 端口、bucket 权限、`AWS_ALLOW_HTTP=true`、`s3_url_style='path'`；**不得**改换为 MinIO

### 4.3 Commit
- [ ] `git add scripts/`
- [ ] `git commit -m "test: add end-to-end smoke test for SeaweedFS + Delta + Polars + DuckDB"`

---

## Phase 5 — Documentation & Config Scaffolding

### 5.1 创建 7 份 ADR（使用 spec §8.1 模板）
模板要求：填好 Title 与 Status=Accepted、Date=<YYYY-MM-DD>、Author=Jiahong Que；正文段落保留 `<...>` 占位符。

- [ ] [`docs/adr/ADR-001-delta-lake-as-table-format.md`](docs/adr/ADR-001-delta-lake-as-table-format.md) — Delta Lake as Table Format
- [ ] [`docs/adr/ADR-002-seaweedfs-as-object-storage.md`](docs/adr/ADR-002-seaweedfs-as-object-storage.md) — SeaweedFS as Object Storage
- [ ] [`docs/adr/ADR-003-dagster-as-orchestration-standard.md`](docs/adr/ADR-003-dagster-as-orchestration-standard.md) — Dagster as Cross-Product-Line Orchestration Standard
- [ ] [`docs/adr/ADR-004-no-governance-tooling.md`](docs/adr/ADR-004-no-governance-tooling.md) — No Governance Tooling in ALH
- [ ] [`docs/adr/ADR-005-project-independence-from-lab-work.md`](docs/adr/ADR-005-project-independence-from-lab-work.md) — Project Independence from Institutional Lab Work
- [ ] [`docs/adr/ADR-006-python-native-compute-no-spark.md`](docs/adr/ADR-006-python-native-compute-no-spark.md) — Python-Native Compute (No Spark/JVM)
- [ ] [`docs/adr/ADR-007-no-dbt-no-dlt-in-alh.md`](docs/adr/ADR-007-no-dbt-no-dlt-in-alh.md) — No dbt or dlt in ALH

### 5.2 [`alh/config/sources.yaml`](alh/config/sources.yaml)
- [ ] 严格按 spec §8.2 写入
- [ ] 包含 `opensky_adsb` 单一 source 条目
- [ ] 字段齐全：type / domain / landing_table / refresh / status / ip_provenance / business_relevance / interview_narrative / cost_to_maintain / notes
- [ ] `ip_provenance` 明确声明 "Public via OpenSky Network terms of use"

### 5.3 [`alh/config/tables.yaml`](alh/config/tables.yaml)
- [ ] 严格按 spec §8.3 写入
- [ ] 包含三张表：`bronze.opensky_adsb_events` / `silver.flight_movements` / `gold.airport_ops_kpis`
- [ ] silver / gold 表正确声明 `source_tables` lineage

### 5.4 [`alh/config/glossary.yaml`](alh/config/glossary.yaml)
- [ ] 严格按 spec §8.4 写入
- [ ] 包含 6 个术语：ADS-B / ICAO24 / Callsign / Bronze / Silver / Gold

### 5.5 [`dashboards/streamlit_app.py`](dashboards/streamlit_app.py)
- [ ] 严格按 spec §8.5 写入
- [ ] `st.set_page_config(page_title="Aviation Lakehouse — ALH", layout="wide")`
- [ ] 内容为 v0.1 placeholder：title / caption / info / markdown stack 说明
- [ ] **不**写真实数据查询逻辑（spec §2 Non-Goal #2）

### 5.6 [`alh/cli.py`](alh/cli.py)
- [ ] 严格按 spec §8.6 写入（覆盖 Phase 1 的占位）
- [ ] `app = typer.Typer(no_args_is_help=True, help="Aviation Lakehouse CLI")`
- [ ] `info` 命令：打印项目信息
- [ ] `smoke` 命令：通过 `importlib.util` 加载 `scripts/smoke_test.py` 并以其 `main()` 返回码退出

### 5.7 [`industry-notes/README.md`](industry-notes/README.md)
- [ ] 严格按 spec §8.7 写入
- [ ] 包含 Naming convention 与 Principles 两节
- [ ] **不**预先创建任何真实 industry note（spec §2 Non-Goal #10）

### 5.8 Final commit
- [ ] `git add docs/ alh/config/ alh/cli.py dashboards/ industry-notes/`
- [ ] `git commit -m "docs: scaffold ADRs, config registry, CLI, and Streamlit placeholder"`

---

## Phase 6 — 验收（spec §9 Acceptance Criteria）

> 11 条全部通过才算 bootstrap 完成。

- [ ] **AC-1**：`git log --pretty=fuller` 显示**每条** commit 的 Author 与 Commit 都是个人姓名 + 个人邮箱
- [ ] **AC-2**：`INDEPENDENCE.md` 在仓库根目录，且是第一条 commit 的唯一内容
- [ ] **AC-3**：`docker compose -f infra/docker-compose.yml up -d` 后 SeaweedFS + Postgres 都 `healthy`
- [ ] **AC-4**：`python scripts/smoke_test.py` 以 `[SUCCESS]` 结束、退出码 0
- [ ] **AC-5**：`dagster dev` 启动无报错，访问 `http://localhost:3000` 可见 bronze → silver → gold 三个 asset 的依赖图
- [ ] **AC-6**：在 Dagster UI 中点击 "Materialize all"，三个 asset 全部成功完成
- [ ] **AC-7**：`streamlit run dashboards/streamlit_app.py` 显示 placeholder 页面
- [ ] **AC-8**：`alh info` 命令（在 `pip install -e ".[dev]"` 之后）能成功运行并打印项目信息
- [ ] **AC-9**：`docs/adr/` 目录下 7 个 ADR 文件全部存在，标题填好、body 可保留 `<...>` 占位
- [ ] **AC-10**：在仓库根执行 `grep -rEi 'FRA-UAS|Avistics|Benjamin Bierwirth|Bernardo' .` 无任何匹配（排除 `.git/`）
- [ ] **AC-11**：在仓库根执行 `grep -rEi 'pyspark|\\bspark\\b|\\bdbt\\b|\\bdlt\\b|openmetadata|ranger|unity catalog|minio|trino|presto|kafka|flink|mlflow|airbyte|fivetran' .`（排除 `.git/` 与 spec / task 文件自身）应无任何代码 / 配置匹配

---

## 收尾

- [ ] 所有 commit 顺序正确（chore → feat → feat → feat → test → docs）
- [ ] `git status` 干净（无未提交修改、无未跟踪文件）
- [ ] 向用户汇报：每个 Phase 已完成、AC 11 条全部勾选、列出后续 Handoff Notes（spec §10）
