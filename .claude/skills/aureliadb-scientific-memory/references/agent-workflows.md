# AureliaDB (`LiaDB`) Agent Workflows & Query Recipes

## 1. Pre-Wave Cohort Saturation & Hold-Out Guard (SQL)
```sql
SELECT cohort_id, cancer_type, pmid, n_samples, is_restricted_holdout, first_seen_exp
FROM cohorts
WHERE is_restricted_holdout = TRUE OR cohort_id IN ('hcc_clca_2024', 'mbl_dkfz_2017')
ORDER BY is_restricted_holdout DESC, cohort_id;
```

## 2. Find Previously Falsified or Null Experiments on Similar Methods (Cypher)
```cypher
MATCH (e:Experiment)-[:APPLIES_METHOD]->(m:Method {id: 'multi_omic_fusion'}),
      (e)-[:TESTED_ON]->(c:Cohort)
WHERE e.outcome_class IN ['FALSIFIED', 'NULL', 'RECOVERY']
RETURN e.id, e.outcome_class, e.oreo_tier, c.id
ORDER BY e.id DESC LIMIT 15;
```

## 3. Trace Which Experiments Distilled a Lesson Learned (Cypher)
```cypher
MATCH (e:Experiment)-[:DISTILLED_LESSON]->(l:Lesson)
WHERE l.id IN ['LL-37', 'LL-38', 'LL-39', 'LL-40']
RETURN l.id, l.title, e.id, e.outcome_class
ORDER BY l.id, e.id;
```

## 4. Audit All Transductive vs Inductive Shifts (`cal_lens` SQL View)
```sql
SELECT exp_id, cohort_id, endpoint, arm_name, ROUND(trans_minus_ind, 4) AS delta, p_boot
FROM v_cal_lens_transductive_audit
LIMIT 15;
```

## 5. Audit All `#335` Random-Panel Illusions (`cal_lens` SQL View)
```sql
SELECT exp_id, cohort_id, endpoint, arm_name, ROUND(random_share_pct, 1) AS rand_pct, flagged_335
FROM v_cal_lens_random_panel_audit
WHERE flagged_335 = TRUE
LIMIT 20;
```

## 6. MCP Server Connection (Antigravity, Claude Code, Codex, Gemini CLI)
```json
{
  "mcpServers": {
    "aureliadb": {
      "command": "uv",
      "args": [
        "run", "--project", "/path/to/aureliadb",
        "aurelia-mcp", "--data-dir", "/path/to/aureliadb/data"
      ]
    }
  }
}
```
