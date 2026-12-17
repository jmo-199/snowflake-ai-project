# Decisions log

## 2026-12-17: Platform and setup
- **Snowflake over Databricks:** deeper existing experience, faster to build; Cortex Agents, Snowpark ML and Container Services cover the full stack.
- **Standard edition, AWS:** lowest credit price; Enterprise features not needed.
- **Dedicated GLASSBOX_DEV role:** never build as ACCOUNTADMIN; mirrors production practice.
- **XS warehouse, 60s auto-suspend, 25-credit monthly cap:** keep warehouse spend predictable.
- **Key-pair auth (SNOWFLAKE_JWT):** no passwords in scripts or config.
