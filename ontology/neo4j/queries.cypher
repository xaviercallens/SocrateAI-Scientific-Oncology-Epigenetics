// OncoGraph queries. Same questions as `python3 -I ontology/oncograph.py leak-check|rollup`.
// Run after load.cypher. Neo4j Community Edition is enough. Research use only.

// Q1. Specialise: all evidence at or below a concept (here triple-negative breast carcinoma's parent, breast cancer).
MATCH (c:Entity {id:'MONDO:0007254'})<-[:IS_A|INSTANCE_OF*0..]-(d:Entity)<-[:ABOUT]-(e)
RETURN d.label AS concept, labels(e) AS kind, e.id AS evidence, e.direction AS direction;

// Q2. Generalise: a claim about a child concept is inherited upwards only as an assumption. List ancestors.
MATCH (c:Entity {id:'MONDO:0005494'})-[:IS_A|INSTANCE_OF*1..]->(a:Entity) RETURN a.id, a.label;

// Q3. R1 independent replication: a replication whose populations overlap (identical, partial) or are not recorded.
MATCH (r:Claim)-[x:REPLICATES|ATTEMPTS_REPLICATION]->(o:Claim),
      (r)-[:USES]->(:Cohort)-[:DRAWN_FROM]->(p1:Population),
      (o)-[:USES]->(:Cohort)-[:DRAWN_FROM]->(p2:Population)
OPTIONAL MATCH (p1)-[ov:OVERLAPS]-(p2)
WITH r, o, type(x) AS rel, p1, p2, coalesce(ov.status, CASE WHEN p1 = p2 THEN 'identical' ELSE 'unknown_pair' END) AS status
WHERE status IN ['identical','partial','unknown','unknown_pair']
RETURN r.id, rel, o.id, p1.id, p2.id, status;

// Q4. R2 train and test drawn from one population (internal hold-out, not external validation).
MATCH (c:Claim)-[:USES {role:'train'}]->(:Cohort)-[:DRAWN_FROM]->(p:Population)<-[:DRAWN_FROM]-(:Cohort)<-[:USES {role:'test'}]-(c)
RETURN c.id, p.id;

// Q5. R3 several null (or positive) claims on one concept and one evaluation population count as one result.
MATCH (c:Claim)-[:USES {role:'evaluation'}]->(:Cohort)-[:DRAWN_FROM]->(p:Population), (c)-[:ABOUT]->(k:Entity)
WITH k, p, c.direction AS direction, collect(DISTINCT c.id) AS claims
WHERE size(claims) > 1
RETURN k.id, p.id, direction, claims;

// Q6. External findings next to ours for one concept, with design and limits (tier L = cited, not recomputed).
MATCH (k:Entity {id:'onco:SubtypeSpecificity'})<-[:ABOUT]-(e)
RETURN labels(e) AS kind, e.id, e.direction, e.design, e.limits, e.pmid;

// Q7. Drugs by target and class.
MATCH (d:Entity)-[:TARGETS]->(g:Entity), (d)-[:INSTANCE_OF]->(cl:Entity)
RETURN d.label, cl.label, g.label;
