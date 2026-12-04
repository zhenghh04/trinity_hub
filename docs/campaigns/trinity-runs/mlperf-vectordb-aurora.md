---
description: "An Aurora MLPerf Storage run measures 7.40× DAOS-versus-Lustre query throughput at nqp=32, with slower DAOS index writes and a server-side scaling ceiling."
---
# MLPerf Storage vector-database benchmark: DAOS vs. Lustre on Aurora

**System:** Aurora · **Type:** Storage/ML benchmark · **Outcome:** :material-database-search: Success

<figure markdown>
  ![A vector database: embeddings in storage, queried for nearest neighbors.](../../assets/campaigns/mlperf-vectordb-aurora-system.png)
  <figcaption>A vector database: embeddings in storage, queried for nearest neighbors.</figcaption>
</figure>

## The ask

*(This campaign predates verbatim prompt logging — the request below is reconstructed from the campaign's recorded intent, not a direct quote.)*

> "Benchmark vector-database datagen and search performance on Aurora comparing the DAOS parallel filesystem against Lustre, then characterize multi-node client scaling of query throughput."

## What happened

This overnight campaign benchmarked MLPerf Storage's DISKANN vector-database workload on Aurora, comparing DAOS against Lustre storage, then scaled out across multiple client nodes. It required several infrastructure fixes along the way: filesystem configuration flags, an isolated software stack to avoid authentication errors, a small patch to capture index-type metadata, and a missing-package bug fix. A production reservation was unavailable, so the campaign ran on the standard production queue instead. The first scaling-sweep attempt failed silently due to a naming/liveness issue; the second, with fixes applied, succeeded.

## Results

<figure markdown>
  ![For the documented nqp=32 pair, DAOS delivered 7.40× Lustre's query throughput, while Lustre's p99 latency was 8.61× DAOS's.](../../assets/campaigns/mlperf-vectordb-aurora.png)
  <figcaption>For the documented nqp=32 pair, DAOS delivered 7.40× Lustre's query throughput, while Lustre's p99 latency was 8.61× DAOS's.</figcaption>
</figure>

- For the documented nqp=32 pair, DAOS search throughput was 2187.8 queries/sec versus Lustre's 295.6 queries/sec (2187.8 / 295.6 = 7.40×); p99 latency was 28.4 ms on DAOS versus 244.4 ms on Lustre, so Lustre's p99 latency relative to DAOS was 244.4 / 28.4 = 8.61×.
- Index-build (write) phase was actually faster on Lustre (227s) than DAOS (492s) — the DAOS pool was in a degraded state during this run, a real caveat worth disclosing.
- Multi-node client aggregate throughput scaled from 1,176 to 1,989 to 2,358 queries/sec as client ranks increased, then plateaued — determined to be the ceiling of the single benchmark server, not a client/network limit.
- Recall@10 = 0.42 for the 100K-vector index.

[← Back to Trinity runs](index.md)
