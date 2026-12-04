# Restoring the T4 inference services after the CellGemma run

The owner authorised freeing the shared Tesla T4 for the first CellGemma pass
("Va en GPU et libère ollama pour ce travail", 2026-12-04). This file records
exactly what was stopped, so it can be put back. Nothing else on the host was
touched; `/opt/hivemind/t4/` was not modified.

## What held the GPU before the run

| pid | What | VRAM | Action taken |
|---|---|---|---|
| 1775 | `llama-server`, alias `hivemind-bee-stars`, port 8294 | 4,818 MiB | **stopped** |
| 1847 | `llama-server` on `hivemind_lean4_jepa...` (JEPA-LeanLM) | 0 MiB | left running; CPU-only, no VRAM |
| 1849 | `ollama serve` (systemd, active) | 0 MiB | left running; it held no VRAM |
| 5029 | `hivemind_producer_agent.py` | 0 MiB | left running; it self-limits at `--min-free-vram-mib 4300` |

Only pid 1775 ever held VRAM. After stopping it, `nvidia-smi` reported
**14,909 MiB free and no compute processes**. `ollama serve` was left active
because it was holding no VRAM; stopping a systemd unit would also have needed
root, which this session does not have.

## Exact command to restart pid 1775

```
/home/callensxavier_gmail_com/gwaya-lite/llama.cpp/build/bin/llama-server \
  -m /mnt/disks/disk-socrateai-local-1/leanmaster/ollama/blobs/sha256-60e05f2100071479f596b964f89f510f057ce397ea22f2833a0cfe029bfc2463 \
  --lora /mnt/disks/disk-socrateai-local-1/hivemind-train/adapters/stars.gguf \
  --alias hivemind-bee-stars \
  -c 4096 -ngl 99 -np 1 --host 127.0.0.1 --port 8294
```

Check it came back with:

```
curl -s 127.0.0.1:8294/health
nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv
```

## Headroom during the CellGemma run

`AGENTS.md` requires at least 4,300 MiB free on the T4 so core HiveMind
inference is never starved. Freeing pid 1775 does not licence spending all of
it. The runner therefore caps itself at **9,000 MiB** (PyTorch
`set_per_process_memory_fraction`, a hard cap: a mistake makes the runner OOM
rather than starve anything else), which leaves more than 4,300 MiB free and
keeps the rule satisfied even with the service stopped. The 4,300 MiB watchdog
stays armed.

`hivemind_producer_agent.py` enforces the same 4,300 MiB floor on its own side,
so it will decline to load a model while the runner is resident. That is the
intended interlock, not a coincidence; it is why the agent was left running.
