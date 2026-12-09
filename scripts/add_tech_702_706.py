import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rich_post_helper import save_batch, strip_tags, count_words

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "scripts", "planned_routes_60_howto_tech.json"), encoding="utf-8") as fp:
    PLANNED_ROUTES = json.load(fp)

CATEGORY = {"name": "Tech", "slug": "tech"}
ADITYA = {"name": "Aditya Yogi", "slug": "aditya-yogi"}
DEEPAK = {"name": "Deepak Singh", "slug": "deepak-singh"}


def check_svg_limits(posts):
    errs = []
    for p in posts:
        pid = p["id"]
        if len(p["svg_badge"]) > 22: errs.append(f"{pid} svg_badge: {len(p['svg_badge'])}")
        if len(p["svg_title_1"]) > 38: errs.append(f"{pid} svg_title_1: {len(p['svg_title_1'])}")
        if len(p["svg_title_2"]) > 38: errs.append(f"{pid} svg_title_2: {len(p['svg_title_2'])}")
        if len(p["svg_sub_1"]) > 78: errs.append(f"{pid} svg_sub_1: {len(p['svg_sub_1'])}")
        if len(p["svg_sub_2"]) > 78: errs.append(f"{pid} svg_sub_2: {len(p['svg_sub_2'])}")
        assert len(p["svg_cards"]) == 3
        for idx, c in enumerate(p["svg_cards"]):
            if len(c["title"]) > 18: errs.append(f"{pid} card {idx} title '{c['title']}': {len(c['title'])}")
            if len(c["sub"]) > 24: errs.append(f"{pid} card {idx} sub '{c['sub']}': {len(c['sub'])}")
            for bk in ("b1", "b2", "b3"):
                if len(c[bk]) > 32: errs.append(f"{pid} card {idx} {bk} '{c[bk]}': {len(c[bk])}")
        if len(p["diagram_title"]) > 65: errs.append(f"{pid} diagram_title: {len(p['diagram_title'])}")
        if len(p["diagram_subtitle"]) > 95: errs.append(f"{pid} diagram_subtitle: {len(p['diagram_subtitle'])}")
        if len(p["diagram_takeaway"]) > 95: errs.append(f"{pid} diagram_takeaway: {len(p['diagram_takeaway'])}")
        assert len(p["diagram_steps"]) == 4
        for idx, s in enumerate(p["diagram_steps"]):
            if len(s["title"]) > 20: errs.append(f"{pid} step {idx} title '{s['title']}': {len(s['title'])}")
            if len(s["line1"]) > 29: errs.append(f"{pid} step {idx} line1 '{s['line1']}': {len(s['line1'])}")
            if len(s["line2"]) > 29: errs.append(f"{pid} step {idx} line2 '{s['line2']}': {len(s['line2'])}")
            if len(s["metric"]) > 25: errs.append(f"{pid} step {idx} metric '{s['metric']}': {len(s['metric'])}")
    if errs:
        print("SVG ERRORS:\n" + "\n".join(errs))
    return errs


def check_meta_and_word_counts(posts):
    errs = []
    for p in posts:
        pid = p["id"]
        if '"' in p["title"]: errs.append(f"{pid} title contains double quotes")
        if '"' in p["metaTitle"]: errs.append(f"{pid} metaTitle contains double quotes")
        if '"' in p["metaDescription"]: errs.append(f"{pid} metaDescription contains double quotes")
        if "<h1" in p["html"].lower() and '"' in "".join(re.findall(r"<h1[^>]*>.*?</h1>", p["html"], re.I | re.S)):
            errs.append(f"{pid} h1 contains double quotes")
        if "<aside" in p["html"].lower(): errs.append(f"{pid} html contains <aside>")
        if not (50 <= len(p["metaTitle"]) <= 68): errs.append(f"{pid} metaTitle len {len(p['metaTitle'])} not in 50-68")
        if not (145 <= len(p["metaDescription"]) <= 160): errs.append(f"{pid} metaDescription len {len(p['metaDescription'])} not in 145-160")
        desc_w = len(strip_tags(p["description"]).split())
        exc_w = len(strip_tags(p["excerpt"]).split())
        m_first_p = re.search(r"<p[^>]*>([\s\S]*?)</p>", p["html"])
        first_p_w = len(strip_tags(m_first_p.group(1)).split()) if m_first_p else 0
        total_w = count_words(p["html"])
        links = re.findall(r'href="(/[^"#?]+)', p["html"])
        print(f"Pre-check #{pid}: desc={desc_w}w, excerpt={exc_w}w, first_p={first_p_w}w, total={total_w}w, metaTitle={len(p['metaTitle'])}c, metaDesc={len(p['metaDescription'])}c, links={len(links)}")
        if not (90 <= desc_w <= 105): errs.append(f"{pid} description words {desc_w} out of 90-105")
        if not (90 <= exc_w <= 105): errs.append(f"{pid} excerpt words {exc_w} out of 90-105")
        if not (90 <= first_p_w <= 115): errs.append(f"{pid} first <p> words {first_p_w} out of 90-115")
        if total_w < 1660: errs.append(f"{pid} total html words {total_w} < 1660")
        if not (4 <= len(links) <= 6): errs.append(f"{pid} link count {len(links)} out of 4-6")
    if errs:
        print("META/WORD ERRORS:\n" + "\n".join(errs))
    return errs


POSTS = [
    {
        "id": 702,
        "slug": "kv-cache-pagedattention-vllm-speculative-decoding-llm-latency-explained",
        "title": "KV Cache, vLLM PagedAttention & Speculative Decoding: LLM Inference Latency Explained",
        "metaTitle": "KV Cache, PagedAttention & Speculative Decoding Explained",
        "metaDescription": "LLM inference bottlenecks explained: prefill FLOPS vs decode HBM bandwidth, KV-cache math, GQA/MLA, vLLM PagedAttention blocks, and speculative decoding.",
        "metaKeywords": "kv cache memory formula, vllm pagedattention explained, llm prefill vs decode bottleneck, speculative decoding rejection sampling, grouped query attention gqa mla, copy on write prefix caching, hbm bandwidth llm latency",
        "description": "Large language model serving splits into two sharply opposing hardware regimes: compute-bound prompt prefill and HBM-bandwidth-bound autoregressive token decode. This engineering guide derives the exact KV-cache memory formula across multi-head, Grouped-Query Attention (GQA), and Multi-Head Latent Attention (MLA) architectures, showing why long context windows quickly exhaust GPU VRAM. You will see how vLLM PagedAttention eliminates up to 80 percent contiguous allocation waste using OS-style virtual memory block tables and Copy-on-Write prefix caching, and how speculative decoding pairs lightweight draft models with parallel target verification to multiply decode throughput without altering output distributions.",
        "excerpt": "Why does a 70B transformer chew through thousands of prompt tokens in milliseconds yet drip out answers at 30 tokens per second? Because prompt prefill saturates Tensor Core FLOPS while autoregressive token decoding stalls waiting on HBM memory buses to stream model weights and KV-cache tensors. This technical breakdown covers exact KV-cache byte math, GQA and DeepSeek MLA compression, non-contiguous vLLM PagedAttention block tables with Copy-on-Write prefix sharing, and lossless speculative decoding verification loops so systems engineers can cut time-to-first-token, inter-token latency, and GPU VRAM fragmentation across production inference clusters.",
        "publishedAt": "2026-12-09T08:45:00.000Z",
        "updatedAt": "2026-12-09T08:45:00.000Z",
        "category": CATEGORY,
        "tags": ["LLM Inference", "vLLM", "PagedAttention", "KV Cache", "Speculative Decoding", "CUDA"],
        "author": ADITYA,
        "altImage": "Four-stage LLM inference architecture diagram showing compute-bound prompt prefill, paged KV-cache virtual block allocation, HBM-bound decode, and parallel speculative verification",
        "svg_badge": "LLM INFERENCE LAB",
        "svg_title_1": "KV Cache & PagedAttention",
        "svg_title_2": "Speculative LLM Decoding",
        "svg_sub_1": "Why prompt prefill hits FLOPS ceilings while token decode stalls on HBM,",
        "svg_sub_2": "and how vLLM virtual blocks plus draft verification cut latency.",
        "svg_cards": [
            {
                "title": "Prefill vs Decode",
                "sub": "Roofline Bottlenecks",
                "b1": "Prefill: GEMM-heavy FLOPS bound",
                "b2": "Decode: 1-2 FLOP/B HBM bound",
                "b3": "GQA/MLA shrinks KV bytes 8x",
            },
            {
                "title": "vLLM PagedAttn",
                "sub": "Virtual Block Tables",
                "b1": "16-token non-contiguous pages",
                "b2": "Cuts 60-80% pre-alloc waste",
                "b3": "CoW shares system prompt KV",
            },
            {
                "title": "Speculative Decode",
                "sub": "Lossless Draft + Verify",
                "b1": "Small draft proposes k tokens",
                "b2": "Target scores k+1 in 1 pass",
                "b3": "Exact distribution acceptance",
            },
        ],
        "diagram_title": "vLLM PagedAttention & Speculative Decoding Latency Pipeline",
        "diagram_subtitle": "How non-contiguous KV blocks and parallel draft verification break the HBM decode wall",
        "diagram_steps": [
            {
                "title": "1. Compute Prefill",
                "line1": "Prompt GEMMs saturate Tensor",
                "line2": "Core FLOPS & fill KV blocks",
                "metric": "Compute-Bound TTFT",
            },
            {
                "title": "2. Page KV Blocks",
                "line1": "Map logical seq to 16-token",
                "line2": "physical VRAM blocks + CoW",
                "metric": "<4% Fragmentation",
            },
            {
                "title": "3. Draft Proposal",
                "line1": "Tiny draft model or head",
                "line2": "emits gamma candidate tokens",
                "metric": "Low-Byte Speculation",
            },
            {
                "title": "4. Target Verify",
                "line1": "1 forward pass checks gamma+1",
                "line2": "via exact rejection sampling",
                "metric": "2-3x Decode Speedup",
            },
        ],
        "diagram_takeaway": "PagedAttention packs batches in VRAM; speculative decoding turns idle FLOPS into tokens.",
        "faq": [
            {
                "title": "Why is prompt prefill compute-bound while autoregressive token generation is memory-bandwidth bound?",
                "description": "During prefill, all N prompt tokens execute simultaneously as large matrix-matrix multiplications (GEMMs), achieving arithmetic intensity above the GPU roofline ridge point (hundreds of FLOPs per byte) so Tensor Cores run near peak utilization. During autoregressive decode at small batch sizes, generating one token multiplies a thin 1xD vector against full model matrices, yielding roughly 1 to 2 FLOPs per byte—forcing Tensor Cores to wait idle while HBM streams tens of gigabytes of weights and KV cache."
            },
            {
                "title": "How much VRAM does the KV cache consume per request on a 70B model?",
                "description": "Using the exact formula 2 * num_layers * num_kv_heads * head_dim * seq_len * batch * bytes_per_elem, a Llama-3 70B model (80 layers, 8 GQA KV heads, head_dim 128) in FP16 (2 bytes) consumes 327,680 bytes (320 KB) per token. At an 8,192-token context, one request needs 2.62 GB; at 128K context, a single user consumes 41.94 GB of KV cache alone unless quantized to FP8 or compressed with MLA."
            },
            {
                "title": "Does vLLM PagedAttention hurt attention kernel speed compared to contiguous FlashAttention?",
                "description": "PagedAttention introduces a small block-table indirection lookup when fetching non-contiguous 16-token K and V pages from HBM, typically adding under 2 to 5 percent kernel overhead on modern CUDA PagedAttention/FlashInfer kernels. That minor indirection cost is vastly outweighed by eliminating 60 to 80 percent internal and external fragmentation, which allows 2x to 4x larger continuous batch sizes in VRAM."
            },
            {
                "title": "Does speculative decoding degrade output quality or alter model probabilities?",
                "description": "No. Standard speculative decoding uses exact rejection sampling (Leviathan et al. / Chen et al.): a candidate token x from draft distribution q(x) is accepted with probability min(1, p(x)/q(x)), and any rejected position samples from normalized max(0, p(x) - q(x)). Mathematically, the resulting token distribution matches sampling directly from the target model p(x) without approximation."
            },
            {
                "title": "When does speculative decoding stop speeding up LLM inference?",
                "description": "Speculative decoding accelerates latency only when the GPU still has spare Tensor Core FLOPS during decode—typically at small to medium batch sizes (batch 1 to 16). Once continuous batching scales to large production batches (64+ concurrent requests), target verification itself becomes compute-bound, so verifying gamma extra tokens per request can actually increase latency."
            }
        ],
        "html": r"""
<p class="lead">Production <strong>LLM inference latency</strong> is governed by two completely different hardware bottlenecks that swap places the instant your prompt finishes processing. While prompt ingestion saturates GPU Tensor Cores with dense matrix math, generating the actual reply token by token stalls on high-bandwidth memory (HBM) buses and balloons VRAM usage through the <strong>KV cache</strong>. In this architecture deep dive, we break down the roofline math separating <strong>prefill vs. decode</strong>, derive exact KV-cache memory formulas for <strong>GQA</strong> and <strong>MLA</strong>, trace how <strong>vLLM PagedAttention</strong> eliminates VRAM fragmentation with virtual memory blocks, and verify why <strong>speculative decoding</strong> delivers lossless speedups.</p>

<h2>1. The Roofline Split: Why Prefill Is Compute-Bound and Decode Is HBM-Bound</h2>
<p>Every modern accelerator—whether an NVIDIA H100 with 989 FP16 Tensor TFLOPS and 3.35 TB/s of <a href="/tech/hbm3e-vs-gddr7-memory-bandwidth-ai-gpu-architecture-explained">HBM3e/HBM3 memory bandwidth</a>, or a consumer RTX GPU—has a hardware <strong>ridge point</strong> defined by peak FLOPS divided by peak memory bandwidth. On an H100 SXM, that ridge point sits near <code>989 TFLOPS / 3.35 TB/s &approx; 295 FLOPs/byte</code>. Any kernel performing fewer than 295 operations per byte fetched from off-chip DRAM is strictly memory-bandwidth bound.</p>
<p>During <strong>prompt prefill</strong>, if a user submits a 2,048-token prompt (or a batch totaling 8,192 tokens), every linear projection and MLP layer executes a large matrix-matrix multiplication (GEMM). Weight matrices are loaded from HBM once into on-chip registers and shared memory, then reused across all 2,048 token vectors simultaneously. Arithmetic intensity climbs past 1,000 FLOPs/byte, saturating systolic Tensor Cores so <strong>Time-to-First-Token (TTFT)</strong> scales linearly with total compute FLOPS.</p>
<p>The moment <strong>autoregressive decode</strong> begins, the workload flips. Generating token <em>t + 1</em> processes only a single new vector per active sequence (<code>M = batch_size</code>). For <code>batch_size = 1</code>, computing <code>y = xW</code> performs roughly <code>2 * d_in * d_out</code> FLOPs while streaming <code>2 * d_in * d_out</code> bytes of FP16 weights from HBM—an arithmetic intensity of roughly <strong>1.0 FLOP/byte</strong>. Over 99% of Tensor Core capacity sits completely idle waiting on HBM buses, making <strong>Time-Per-Output-Token (TPOT)</strong> almost purely a function of <code>(model_weights_bytes + kv_cache_bytes_read) / hbm_bandwidth</code>.</p>

<figure class="diagram-figure my-6">
  <img src="/posts/kv-cache-pagedattention-vllm-speculative-decoding-llm-latency-explained-diagram.svg" alt="Four-stage LLM inference architecture diagram showing compute-bound prompt prefill, paged KV-cache virtual block allocation, HBM-bound decode, and parallel speculative verification" width="1200" height="460" />
  <figcaption>End-to-end LLM serving pipeline: dense GEMM prefill populates non-contiguous PagedAttention blocks, while speculative decoding converts idle decode Tensor Core FLOPS into multi-token verification.</figcaption>
</figure>

<h2>2. Exact KV-Cache Memory Sizing Math, GQA &amp; Multi-Head Latent Attention</h2>
<p>Without a Key-Value (KV) cache, generating token <em>N</em> would recompute key and value projections for all <code>1..N-1</code> preceding tokens at every step—an <code>O(N^2)</code> disaster. Caching previous <code>K</code> and <code>V</code> tensors reduces each decode step to <code>O(N)</code> attention reads over past tokens, but creates a massive VRAM footprint governed by this exact formula:</p>

<pre><code>KV_bytes = 2 * num_layers * num_kv_heads * head_dim * seq_len * batch_size * bytes_per_elem</code></pre>

<p>The leading factor of <code>2</code> accounts for storing both <strong>Key</strong> and <strong>Value</strong> tensors. Notice why architectural innovations like <strong>Grouped-Query Attention (GQA)</strong> and <strong>Multi-Head Latent Attention (MLA)</strong> matter so dramatically when serving long contexts:</p>
<ul>
  <li><strong>Standard Multi-Head Attention (MHA, e.g., original Llama-1/2 65B):</strong> Every query head owns a dedicated K and V head (<code>num_kv_heads = num_q_heads = 64</code>). With 80 layers, <code>head_dim = 128</code>, and FP16 (2 bytes), a single token consumes <code>2 * 80 * 64 * 128 * 2 = 2.62 MB/token</code>. An 8K context burns <strong>20.97 GB per user</strong>—making concurrent batching nearly impossible on an 80 GB GPU.</li>
  <li><strong>Grouped-Query Attention (GQA, e.g., Llama-3 70B &amp; Qwen2.5):</strong> Multiple query heads (typically 8 query heads) share a single K/V head, dropping <code>num_kv_heads</code> from 64 to 8. Per-token KV size collapses 8x to <code>2 * 80 * 8 * 128 * 2 = 327,680 bytes</code> (~320 KB/token). At 8K tokens, one request uses <strong>2.62 GB</strong>; however, at 128K context, one request still consumes <strong>41.94 GB</strong>—and every decode step must stream that entire KV state across HBM alongside weights!</li>
  <li><strong>Multi-Head Latent Attention (MLA, DeepSeek-V2 / V3):</strong> Instead of caching uncompressed K and V heads, MLA projects hidden states down into a single low-rank compressed latent vector <code>c_KV</code> (e.g., <code>d_c = 512</code>) plus a tiny decoupled RoPE key (<code>d_r = 64</code>). During inference, up-projection matrices <code>W_UK</code> and <code>W_UV</code> are algebraically absorbed into query and output projections, shrinking KV cache per token by <strong>85–93%</strong> compared to standard MHA while preserving full expressive rank.</li>
</ul>

<pre><code># Exact KV-Cache Sizing Calculator (Python)
def kv_cache_gb(layers, kv_heads, head_dim, seq_len, batch=1, bytes_per_elem=2):
    total_bytes = 2 * layers * kv_heads * head_dim * seq_len * batch * bytes_per_elem
    return total_bytes / (1024 ** 3)

# Llama-3 70B (GQA-8): 80 layers, 8 kv_heads, 128 head_dim
print(f"FP16 @ 32K batch=8: {kv_cache_gb(80, 8, 128, 32768, batch=8, bytes_per_elem=2):.2f} GB")  # 80.00 GB!
print(f"FP8  @ 32K batch=8: {kv_cache_gb(80, 8, 128, 32768, batch=8, bytes_per_elem=1):.2f} GB")  # 40.00 GB</code></pre>

<h2>3. How vLLM PagedAttention Eliminates 60–80% VRAM Fragmentation</h2>
<p>Early serving engines (like naive Hugging Face Transformers or first-generation FasterTransformer) pre-allocated a contiguous VRAM tensor sized to <code>max_sequence_length</code> for every incoming request because CUDA attention kernels expected strided contiguous layouts. That static reservation created three catastrophic memory leaks totaling <strong>60% to 80% wasted HBM</strong>:</p>
<ol>
  <li><strong>Internal fragmentation (over-reservation):</strong> A request capped at <code>max_model_len = 8,192</code> might finish after 450 tokens, yet 7,742 slots sat reserved and unreachable by other concurrent users for the entire request lifetime.</li>
  <li><strong>External fragmentation:</strong> Variable-length allocations via GPU caching allocators leave non-coalesced gaps between active sequences, causing Out-Of-Memory (OOM) crashes even when total free VRAM exceeds the needed size.</li>
  <li><strong>Duplicate prefix storage:</strong> Ten thousand API requests sharing an identical 3,000-token system prompt or few-shot RAG context recomputed and stored 10,000 redundant copies of the exact same KV tensors.</li>
</ol>
<p><strong>vLLM PagedAttention</strong> solves all three by borrowing virtual memory paging directly from operating system kernels (much like <a href="/tech/android-16kb-memory-page-size-architecture-performance-battery-impact">virtual memory page tables</a> in OS kernels). Instead of allocating one contiguous buffer per sequence, vLLM partitions GPU KV VRAM into fixed-size <strong>physical KV blocks</strong>—typically holding <code>block_size = 16</code> or <code>32</code> tokens of K and V states per layer. Each sequence maintains a lightweight <strong>Block Table</strong> mapping contiguous logical token blocks (<code>Logical Block 0, 1, 2...</code>) to scattered physical VRAM block IDs (<code>Physical Block 7, 1, 14...</code>).</p>
<p>Physical blocks are allocated lazily only when the previous 16-token block fills up, capping internal fragmentation strictly at <code>&lt; block_size - 1</code> tokens per sequence (under 4% in practice) and reducing external fragmentation to zero. Better yet, PagedAttention enables <strong>Copy-on-Write (CoW)</strong> and <strong>Automatic Prefix Caching (APC)</strong>: multiple requests or parallel beam-search branches share pointers to the exact same physical blocks for common system prompts, tracking a reference count per block. Only when a branch appends a divergent token inside a partially filled block does vLLM copy that single physical block and decrement the old reference count.</p>

<div class="callout">
  <strong>Custom CUDA PagedAttention Kernel Trade-off:</strong> Standard FlashAttention assumes contiguous <code>[seq_len, heads, head_dim]</code> pointers. PagedAttention kernels (and FlashInfer) accept an extra <code>block_tables[batch, max_num_blocks]</code> integer array, issuing indirect global/HBM loads per 16-token tile. Thanks to coalesced warp reads across <code>head_dim = 128</code>, this pointer indirection costs under 3–5% attention kernel time while unlocking 2x–4x higher continuous batch throughput.
</div>

<h2>4. Speculative Decoding: Turning Idle Decode FLOPS Into Verified Tokens</h2>
<p>Even with PagedAttention maximizing batch size and FP8 KV compression cutting memory reads in half, single-user or low-concurrency decode latency remains pinned by weight reads from HBM. <strong>Speculative decoding</strong> attacks this bottleneck using an idea analogous to <a href="/tech/branch-prediction-speculative-execution-tage-spectre-mitigation-cost">CPU branch prediction and speculative execution</a>: spend tiny amounts of cheap memory or spare Tensor Core compute to guess ahead, then verify multiple tokens in one parallel pass.</p>
<p>Because verifying <em>&gamma; + 1</em> tokens simultaneously through a 70B target model <code>M_p</code> requires loading the 70B weights from HBM <strong>only once</strong>—running a small batch GEMM of size <code>&gamma; + 1</code> across Tensor Cores that would otherwise sit idle—verifying 5 candidate tokens takes almost the exact same wall-clock time as generating 1 token! The workflow executes in three strict phases:</p>
<ol>
  <li><strong>Draft Proposal:</strong> A fast draft source <code>M_q</code> (such as a 0.5B–1.5B companion model, quantized draft, Medusa multi-token heads, or <strong>EAGLE-2/3</strong> feature-level autoregressive heads) generates <code>&gamma;</code> (typically 4–6) candidate tokens sequentially, recording each draft probability <code>q(x_i)</code>.</li>
  <li><strong>Parallel Target Scoring:</strong> The target model <code>M_p</code> runs a single forward pass over the prefix plus all <code>&gamma;</code> draft tokens using a causal attention mask, producing target probability distributions <code>p(x_1), ..., p(x_{&gamma;+1})</code> simultaneously.</li>
  <li><strong>Lossless Rejection Sampling:</strong> Walking left-to-right for <code>i = 1..&gamma;</code>, draw a uniform random number <code>r ~ U(0, 1)</code>. If <code>r &lt; min(1, p(x_i) / q(x_i))</code>, accept token <code>x_i</code>. At the first rejection, discard all subsequent draft tokens, resample a corrected token from the residual distribution <code>norm(max(0, p(x_i) - q(x_i)))</code>, and exit. If all <code>&gamma;</code> tokens are accepted, sample the bonus token <code>x_{&gamma;+1}</code> directly from <code>p(x_{&gamma;+1})</code>—yielding <code>&gamma; + 1</code> tokens in a single target pass!</li>
</ol>

<pre><code># Lossless Speculative Decoding Acceptance Loop (Conceptual)
def verify_speculative_step(draft_tokens, q_probs, p_probs):
    accepted = []
    for x, q_dist, p_dist in zip(draft_tokens, q_probs, p_probs[:-1]):
        ratio = p_dist[x] / max(q_dist[x], 1e-9)
        if random_uniform() < min(1.0, ratio):
            accepted.append(x)
        else:
            # Resample from normalized max(0, p - q) to guarantee exact distribution p
            residual = clamp_min(p_dist - q_dist, 0.0)
            residual /= residual.sum()
            accepted.append(sample_categorical(residual))
            return accepted
    # All gamma tokens accepted: emit bonus token from target's final logit
    accepted.append(sample_categorical(p_probs[-1]))
    return accepted</code></pre>

<h2>5. Comparing LLM Inference Optimization Techniques</h2>
<table>
  <thead>
    <tr>
      <th>Technique</th>
      <th>Primary Bottleneck Solved</th>
      <th>VRAM Impact</th>
      <th>Latency / Throughput Gain</th>
      <th>Key Production Limitation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>GQA / MLA</strong></td>
      <td>KV-cache size &amp; decode HBM reads</td>
      <td>4x to 14x smaller KV footprint</td>
      <td>Enables 32K–128K batches without OOM</td>
      <td>Baked into model architecture during pretraining</td>
    </tr>
    <tr>
      <td><strong>vLLM PagedAttention</strong></td>
      <td>Contiguous VRAM fragmentation</td>
      <td>Eliminates 60–80% allocation waste</td>
      <td>2x–4x higher serving throughput via batching</td>
      <td>2–5% kernel indirection overhead; requires block manager</td>
    </tr>
    <tr>
      <td><strong>CoW Prefix Caching</strong></td>
      <td>Redundant system-prompt prefill</td>
      <td>Deduplicates shared KV pages across users</td>
      <td>Up to 80–95% lower TTFT on warm RAG prefixes</td>
      <td>Cache eviction thrash if prompt prefixes lack commonality</td>
    </tr>
    <tr>
      <td><strong>FP8 KV Cache</strong></td>
      <td>Long-context VRAM &amp; bandwidth</td>
      <td>2x KV reduction vs FP16/BF16</td>
      <td>~1.4–1.8x faster decode at high context lengths</td>
      <td>Needs per-head scaling factors; minor accuracy risk on retrieval</td>
    </tr>
    <tr>
      <td><strong>Speculative Decoding</strong></td>
      <td>Low-batch HBM weight-streaming wall</td>
      <td>+1–3 GB for small draft model / EAGLE head</td>
      <td>1.8x–3.2x lower TPOT on code &amp; structured text</td>
      <td>Speedup vanishes at high batch sizes (&gt;32–64) when FLOPS saturate</td>
    </tr>
  </tbody>
</table>

<h2>6. Production Tuning in vLLM &amp; When Optimizations Collide</h2>
<p>Deploying these subsystems together in vLLM requires aligning block sizes, quantization formats, and batch concurrency limits with your workload profile (see also our breakdown of <a href="/tech/flashattention-3-sram-tiling-fp8-tensor-cores-gpu-kernel-explained">FlashAttention-3 SRAM tiling and FP8 kernels</a> and <a href="/tech/npu-quantization-int4-int8-fp16-gguf-mobile-llm-inference-explained">INT4/FP8 quantization trade-offs</a>). A typical low-latency vLLM production command looks like this:</p>

<pre><code>vllm serve meta-llama/Llama-3.3-70B-Instruct \
  --tensor-parallel-size 4 \
  --block-size 16 \
  --enable-prefix-caching \
  --kv-cache-dtype fp8 \
  --enable-chunked-prefill \
  --max-num-batched-tokens 8192 \
  --speculative-config '{"model": "yuhuili/EAGLE3-LLaMA3.3-Instruct-70B", "num_speculative_tokens": 5}'</code></pre>

<p>Notice <code>--enable-chunked-prefill</code>: without chunked prefill, a single user pasting a 32K document stalls every decoding user in the batch for hundreds of milliseconds while prefill monopolizes Tensor Cores. Chunked prefill slices that 32K prompt into 512-token or 2,048-token chunks and piggybacks active decode tokens into the exact same step, smoothing p99 inter-token latency. Meanwhile, monitor your speculative acceptance rate (<code>mean_acceptance_length</code>): coding, JSON extraction, and RAG summarization regularly exceed 3.0–4.0 accepted tokens per step, whereas high-entropy creative writing drops toward 1.5—at which point disabling speculation at peak traffic saves Tensor Core budget for continuous batching. If you run models locally on desktop or workstation hardware rather than multi-GPU servers, check how <a href="/tech/unified-memory-architecture-apple-silicon-amd-strix-halo-vs-pcie-vram">unified memory architectures compare to discrete VRAM</a> for bandwidth-bound decoding.</p>
""",
    },
    {
        "id": 703,
        "slug": "flashattention-3-sram-tiling-fp8-tensor-cores-gpu-kernel-explained",
        "title": "FlashAttention-3 Explained: SRAM Tiling, TMA Warpgroups & FP8 Hadamard Kernels",
        "metaTitle": "FlashAttention-3 Explained: SRAM Tiling, TMA & FP8 Kernels",
        "metaDescription": "How FlashAttention-3 speeds up GPU attention: HBM vs SM SRAM speeds, online softmax rescaling, Hopper TMA warpgroup ping-ponging, and FP8 Hadamard kernels.",
        "metaKeywords": "flashattention 3 explained, sram tiling online softmax, hopper tma wgmma warpgroup, flashattention fp8 hadamard transform, gpu hbm bandwidth bottleneck, inter warpgroup ping pong scheduling, cuda attention kernel optimization",
        "description": "Standard scaled dot-product attention chokes modern AI GPUs because materializing N-by-N score and probability matrices in off-chip HBM overwhelms memory bandwidth long before Tensor Cores hit peak math throughput. This GPU kernel architecture guide explains how FlashAttention fuses QK-transpose, softmax, and value multiplication inside fast on-chip SM SRAM tiles via online softmax rescaling without ever writing N-by-N matrices to HBM. It then breaks down what FlashAttention-3 introduces on NVIDIA Hopper and Blackwell GPUs: asynchronous TMA producer-consumer warpgroups, inter-warpgroup ping-pong scheduling across Tensor and CUDA units, and blockwise FP8 quantization paired with Hadamard incoherent processing.",
        "excerpt": "Why did FlashAttention-2 still leave nearly 65 percent of an NVIDIA H100 GPU idle? While IO-aware SRAM tiling and online softmax already eliminated quadratic HBM traffic from attention, synchronous warpgroup barriers still stalled Tensor Cores whenever CUDA special function units calculated exponentials. FlashAttention-3 redesigns the GPU attention kernel specifically around Hopper TMA asynchronous memory engines, producer-consumer warpgroup specialization, inter-warpgroup ping-pong GEMM-softmax overlapping, and Hadamard-rotated FP8 quantization. Learn the exact memory hierarchy math, online rescaling equations, and kernel trade-offs pushing attention throughput past 740 TFLOPS in FP16 and 1.2 PFLOPS in FP8.",
        "publishedAt": "2026-12-09T08:35:00.000Z",
        "updatedAt": "2026-12-09T08:35:00.000Z",
        "category": CATEGORY,
        "tags": ["FlashAttention-3", "CUDA", "Hopper H100", "FP8", "GPU Kernels", "SRAM Tiling"],
        "author": DEEPAK,
        "altImage": "Four-stage FlashAttention-3 GPU kernel pipeline showing asynchronous TMA global-to-SRAM tiling, WGMMA Tensor Core GEMM, inter-warpgroup ping-pong softmax, and FP8 Hadamard quantization",
        "svg_badge": "GPU KERNEL INTERNALS",
        "svg_title_1": "FlashAttention-3 Internals",
        "svg_title_2": "SRAM Tiling & FP8 Hopper",
        "svg_sub_1": "How online softmax tiling eliminates O(N^2) HBM writes inside SM SRAM,",
        "svg_sub_2": "and how Hopper TMA warpgroups + Hadamard FP8 hit 1.2 PFLOPS.",
        "svg_cards": [
            {
                "title": "HBM vs SM SRAM",
                "sub": "Eliminating O(N^2) I/O",
                "b1": "HBM3: 3.35 TB/s vs 20+ TB/s SRAM",
                "b2": "Never writes N x N S/P to HBM",
                "b3": "Online softmax rescales m & l",
            },
            {
                "title": "Hopper Async TMA",
                "sub": "Ping-Pong Warpgroups",
                "b1": "Producer loads K/V via TMA",
                "b2": "Consumer runs WGMMA + softmax",
                "b3": "2 warpgroups overlap GEMM/SFU",
            },
            {
                "title": "Hadamard FP8",
                "sub": "Blockwise E4M3 Math",
                "b1": "1.2+ PFLOPS on H100 Tensor",
                "b2": "Incoherent H spreads outliers",
                "b3": "Cut error 2.6x vs naive FP8",
            },
        ],
        "diagram_title": "FlashAttention-3 Asynchronous Hopper Kernel Execution Pipeline",
        "diagram_subtitle": "Overlapping TMA HBM transfers, WGMMA matrix math, and warpgroup softmax inside 228 KB SM SRAM",
        "diagram_steps": [
            {
                "title": "1. TMA Async Load",
                "line1": "Producer warpgroup streams",
                "line2": "K_j, V_j tiles to SMEM",
                "metric": "Zero Register Stall",
            },
            {
                "title": "2. Hadamard + GEMM",
                "line1": "Optional FP8 rotation +",
                "line2": "WGMMA computes Q * K_j^T",
                "metric": "Async Tensor Core",
            },
            {
                "title": "3. Online Softmax",
                "line1": "Warpgroup B runs exp2 &",
                "line2": "rescales O_i while A GEMMs",
                "metric": "Ping-Pong Overlap",
            },
            {
                "title": "4. Final Epilogue",
                "line1": "Normalize O_i /= l_i and",
                "line2": "write final tile to HBM",
                "metric": "740+ TF16 / 1.2 PF8",
            },
        ],
        "diagram_takeaway": "FlashAttention-3 fuses TMA, ping-pong WGMMA, and Hadamard FP8 for near-roofline speed.",
        "faq": [
            {
                "title": "Why does standard PyTorch scaled dot-product attention bottleneck on HBM bandwidth?",
                "description": "Unfused attention computes S = QK^T, writes the full N x N matrix to HBM, reads S back to compute P = softmax(S), writes N x N matrix P to HBM, and reads P and V to compute O = PV. At sequence length N = 32,768, one attention head's N x N FP16 matrix is 2.14 GB per layer—forcing 15 to 30x slower HBM traffic to dominate runtime while Tensor Cores sit idle."
            },
            {
                "title": "How does online softmax compute exact attention without seeing all keys at once?",
                "description": "Online softmax tracks two small per-row statistics in registers: the running maximum logit m_i and the running exponential sum l_i. When a new K_j tile produces a larger local maximum m_new, the kernel multiplies previous l_i and output accumulator O_i by exp(m_old - m_new) before adding the new tile contribution, yielding bit-for-bit mathematically equivalent results to full-row softmax."
            },
            {
                "title": "What is the main speedup difference between FlashAttention-2 and FlashAttention-3?",
                "description": "FlashAttention-2 relies on synchronous Ampere-style warp scheduling where Tensor Core GEMMs and CUDA softmax exponentials wait on one another, reaching roughly 35 percent of H100 FP16 peak (~330 TFLOPS). FlashAttention-3 exploits Hopper asynchronous TMA and WGMMA instructions plus inter-warpgroup ping-pong scheduling to overlap GEMM and softmax simultaneously, hitting ~740–840 TFLOPS in FP16."
            },
            {
                "title": "Why does FlashAttention-3 apply a Hadamard transform before FP8 quantization?",
                "description": "Large transformers develop sharp activation outliers (attention sinks and channel spikes) that exceed FP8 E4M3 dynamic range or crush normal values to zero under a shared block scale. Multiplying Q and K by an orthogonal Walsh-Hadamard matrix H preserves inner products ((QH)(KH)^T = QK^T) while smearing outliers smoothly across all coordinates, cutting FP8 quantization RMSE by roughly 2.6x."
            },
            {
                "title": "Can FlashAttention-3 run on NVIDIA RTX 4090 or Ampere A100 GPUs?",
                "description": "No, FlashAttention-3's core async TMA and WGMMA warpgroup instructions require Hopper (sm_90a, H100/H200) or newer Blackwell data-center architectures. Ampere (A100, RTX 3090) and Ada Lovelace (RTX 4090) lack hardware TMA and warpgroup MMA, so they run FlashAttention-2 or SageAttention-style warp-level kernels instead."
            }
        ],
        "html": r"""
<p class="lead">Standard scaled dot-product attention is notoriously slow on modern AI accelerators because it treats off-chip GPU memory as if it were free. Materializing <code>N &times; N</code> score and probability matrices in off-chip HBM overwhelms memory buses by 15x to 30x relative to on-chip <strong>SM SRAM</strong>, starving Tensor Cores during long-context training and <a href="/tech/kv-cache-pagedattention-vllm-speculative-decoding-llm-latency-explained">LLM inference prefill</a>. In this kernel architecture deep dive, we unpack how <strong>FlashAttention</strong> fuses attention into SRAM tiles via <strong>online softmax</strong>, and how <strong>FlashAttention-3</strong> leverages NVIDIA Hopper asynchronous <strong>TMA</strong>, inter-warpgroup <strong>ping-pong scheduling</strong>, and <strong>Hadamard FP8</strong> quantization to reach 1.2 PFLOPS.</p>

<h2>1. Why Standard Attention Chokes on GPU HBM Bandwidth</h2>
<p>Consider standard attention: <code>S = QK<sup>T</sup> / &radic;d</code>, <code>P = softmax(S)</code>, and <code>O = PV</code>. Inside an NVIDIA H100 SXM GPU, 132 Streaming Multiprocessors (SMs) deliver 989 TFLOPS of FP16 matrix math via <a href="/tech/npu-vs-gpu-vs-tpu-matrix-multiplication-systolic-arrays-explained">systolic Tensor Cores</a>, yet all SMs share a single off-chip <a href="/tech/hbm3e-vs-gddr7-memory-bandwidth-ai-gpu-architecture-explained">HBM3 memory pool</a> capped at 3.35 TB/s. Meanwhile, each SM possesses 256 KB of combined on-chip L1/Shared Memory (configured up to <strong>228 KB of SM SRAM</strong> per SM on Hopper), delivering well over 20–30 TB/s aggregate on-chip bandwidth.</p>
<p>Unfused PyTorch attention kernels write the full <code>N &times; N</code> matrix <code>S</code> from SRAM out to HBM, launch a separate softmax kernel that reads <code>S</code> from HBM and writes <code>P</code> back to HBM, and finally launch a second GEMM kernel reading <code>P</code> and <code>V</code> from HBM. Because <code>S</code> and <code>P</code> scale quadratically as <code>O(N<sup>2</sup>)</code>, at <code>N = 32,768</code> tokens with 32 attention heads, <code>S</code> and <code>P</code> require over <strong>68 GB of HBM traffic per layer per pass</strong>. Even though softmax performs tiny <code>O(N<sup>2</sup>)</code> elementwise exponentials compared to <code>O(N<sup>2</sup> d)</code> GEMMs, those HBM round-trips dominate wall-clock latency.</p>

<figure class="diagram-figure my-6">
  <img src="/posts/flashattention-3-sram-tiling-fp8-tensor-cores-gpu-kernel-explained-diagram.svg" alt="Four-stage FlashAttention-3 GPU kernel pipeline showing asynchronous TMA global-to-SRAM tiling, WGMMA Tensor Core GEMM, inter-warpgroup ping-pong softmax, and FP8 Hadamard quantization" width="1200" height="460" />
  <figcaption>FlashAttention-3 execution inside a single Hopper SM: asynchronous TMA feeds K/V tiles while two consumer warpgroups ping-pong between Tensor Core WGMMA and SFU online softmax.</figcaption>
</figure>

<h2>2. IO-Aware SRAM Tiling &amp; Online Softmax Rescaling</h2>
<p><strong>FlashAttention</strong> (Dao et al.) eliminates every single <code>N &times; N</code> HBM read and write by keeping intermediate <code>S<sub>ij</sub></code> and <code>P<sub>ij</sub></code> tiles strictly inside fast on-chip SM SRAM (Shared Memory) and registers. The kernel partitions <code>Q</code> into row blocks of size <code>B<sub>r</sub></code> (e.g., 64 or 128 tokens) and streams <code>K</code> and <code>V</code> in column blocks of size <code>B<sub>c</sub></code> inside an inner loop.</p>
<p>The mathematical obstacle is softmax: normalizing row <em>i</em> requires dividing by <code>&sum;<sub>j</sub> exp(S<sub>ij</sub> - m<sub>i</sub>)</code> across <em>all</em> keys from <code>1</code> to <code>N</code>, which aren't simultaneously resident in 228 KB SRAM. FlashAttention resolves this using <strong>online softmax rescaling</strong> (Milakov &amp; Gimelshein). For each query row in registers, the kernel maintains two tiny running vectors—running row maximum <code>m<sub>i</sub></code> and running exponential denominator <code>l<sub>i</sub></code>—plus unnormalized output accumulator <code>O<sub>i</sub></code>:</p>

<pre><code># Online Softmax Tile Update (Per Q_i block across K_j, V_j tiles)
m_prev = m_i
S_ij = Q_i @ K_j.T * inv_sqrt_d           # Computed in Tensor Cores (registers/SRAM)
m_new = max(m_prev, rowmax(S_ij))         # New running maximum logit
P_ij = exp2((S_ij - m_new) * log2_e)      # Fast hardware MUFU.EX2 instruction
alpha = exp2((m_prev - m_new) * log2_e)   # Correction factor for earlier tiles

l_i = l_i * alpha + rowsum(P_ij)          # Rescale old denominator + add tile sum
O_i = O_i * alpha + P_ij @ V_j            # Rescale old output + accumulate V_j

# After looping over all K_j, V_j tiles:
O_i = O_i / l_i                           # Single final division before HBM store</code></pre>

<p>Notice the subtle compiler optimization inside real CUDA kernels: instead of calling base-<em>e</em> <code>exp(x)</code>, FlashAttention uses <code>exp2(x * log2(e))</code> because NVIDIA SMs execute base-2 exponential natively in hardware on the Special Function Unit (SFU / <code>MUFU.EX2</code>). During training's backward pass, FlashAttention stores only the final <code>O</code> and log-sum-exp vector <code>L<sub>i</sub> = m<sub>i</sub> + ln(l<sub>i</sub>)</code> (just <code>O(N)</code> bytes!) in HBM, recomputing <code>S<sub>ij</sub></code> and <code>P<sub>ij</sub></code> on the fly in SRAM—achieving up to 10x–20x memory savings and 3x speedups over unfused PyTorch.</p>

<h2>3. What FlashAttention-3 Adds on Hopper &amp; Blackwell: Async TMA &amp; Ping-Pong Warpgroups</h2>
<p>Despite eliminating HBM bottlenecks, <strong>FlashAttention-2</strong> hit a frustrating ceiling on NVIDIA Hopper (H100): it achieved only <strong>~35% of theoretical FP16 Tensor Core peak (~330 TFLOPS)</strong>. Why? Because FlashAttention-2 executes synchronously within each warp. While CUDA SFUs compute <code>exp2</code> and row reductions for softmax, the Tensor Cores sit completely idle—and SFU throughput on an H100 is roughly <strong>1/16th</strong> of Tensor Core throughput! Additionally, copying tiles from HBM into Shared Memory consumed warp register instructions and blocked execution.</p>
<p><strong>FlashAttention-3</strong> solves these stalls by redesigning the kernel around three Hopper/Blackwell hardware primitives:</p>
<ol>
  <li><strong>Asynchronous TMA Producer-Consumer Specialization:</strong> Hopper introduces the <strong>Tensor Memory Accelerator (TMA, <code>cp.async.bulk.tensor</code>)</strong>, a dedicated hardware DMA engine inside each SM that copies multidimensional tiles directly from HBM to Shared Memory without spending warp instructions or polluting registers. FlashAttention-3 splits warpgroups (groups of 128 threads = 4 warps) into dedicated <strong>Producer</strong> warpgroups (issuing TMA async loads into a circular multi-stage SMEM ring buffer) and <strong>Consumer</strong> warpgroups (executing async <code>wgmma.mma_async</code> Tensor Core instructions). Using <code>setmaxnreg</code>, producer warpgroups shed unused registers down to ~24–40 per thread and donate them to consumer warpgroups (up to 232–256 registers/thread) so larger tiles fit without spilling!</li>
  <li><strong>Inter-Warpgroup Ping-Pong Scheduling:</strong> Rather than running one big consumer warpgroup that alternates between Tensor Core GEMM and SFU softmax, FlashAttention-3 runs <strong>two consumer warpgroups</strong> working on adjacent query tiles (<code>Q<sub>0</sub></code> and <code>Q<sub>1</sub></code>) synchronized via named hardware barriers (<code>bar.sync</code>). While Warpgroup 1 occupies the Tensor Cores executing <code>WGMMA</code> matrix multiplication, Warpgroup 2 occupies the SFU/CUDA pipelines computing <code>exp2</code> softmax and rescaling—then they swap roles cleanly in a two-phase ping-pong dance.</li>
  <li><strong>Overlapping Softmax with Next-Tile GEMM (Intra-Warpgroup 2-Stage Pipeline):</strong> Even inside a single warpgroup, because <code>wgmma</code> executes asynchronously in hardware, FlashAttention-3 starts softmax on tile <code>j</code> while <code>wgmma</code> computes <code>QK<sup>T</sup></code> for tile <code>j+1</code> in parallel, hiding SFU latency almost completely and pushing H100 FP16 throughput from ~330 TFLOPS up to <strong>740–840 TFLOPS (~75–85% hardware utilization)</strong>.</li>
</ol>

<div class="callout">
  <strong>Why <code>WGMMA</code> Reads Inputs Directly From SMEM:</strong> Unlike Ampere's <code>mma.sync</code> which required loading both A and B matrices from Shared Memory into registers first, Hopper's <code>wgmma.mma_async</code> reads operand B (and optionally A) directly from Shared Memory descriptors, slashing register pressure and enabling massive <code>128 &times; 128</code> or <code>128 &times; 256</code> register-resident tiles.
</div>

<h2>4. Blockwise FP8 Quantization &amp; Incoherent Hadamard Processing</h2>
<p>Hopper's FP8 Tensor Cores double peak math throughput to <strong>1,979 TFLOPS</strong> (using <code>E4M3</code> for forward activations/weights and <code>E5M2</code> for wider-range backward gradients). However, naively casting <code>Q</code>, <code>K</code>, and <code>V</code> to FP8 destroys attention accuracy in modern LLMs like Llama-3 or Gemma because of two hardware realities: first, <strong>attention sinks and channel outliers</strong> create isolated coordinates with magnitudes 20x–100x larger than neighboring values, forcing a coarse per-tensor FP8 scale to underflow normal values to zero; second, Hopper's <code>WGMMA</code> accumulates FP8 products inside lower-precision FP22 internal accumulators before adding to FP32, causing layout transposition hazards when scaling <code>V</code> across sequence columns.</p>
<p>FlashAttention-3 conquers FP8 accuracy collapse with two techniques:</p>
<ul>
  <li><strong>Blockwise (Per-Tile) Quantization:</strong> Instead of one global scale per tensor, FlashAttention-3 computes independent scale factors per <code>B<sub>r</sub></code> / <code>B<sub>c</sub></code> block (and uses hardware TMA/LDSM in-register transpose kernels to convert <code>V</code> from token-major to head-dim-major layout cleanly).</li>
  <li><strong>Incoherent Processing via Orthogonal Hadamard Transform:</strong> Before quantizing <code>Q</code> and <code>K</code> into FP8, FlashAttention-3 multiplies both by a randomized orthogonal Hadamard matrix <code>H</code> (<code>Q' = Q H</code>, <code>K' = K H</code>, implemented via a fast <code>O(d log d)</code> Walsh-Hadamard butterfly using only additions/subtractions and sign flips!). Because <code>H</code> is orthogonal (<code>H H<sup>T</sup> = I</code>), dot products remain mathematically invariant: <code>(Q H)(K H)<sup>T</sup> = Q H H<sup>T</sup> K<sup>T</sup> = Q K<sup>T</sup></code>. Yet multiplying by <code>H</code> smears sharp channel outlier spikes evenly across all <code>d</code> dimensions into a near-Gaussian distribution—cutting FP8 quantization error by <strong>2.6x</strong> and pushing H100 attention past <strong>1.2–1.3 PFLOPS</strong>!</li>
</ul>

<h2>5. Attention Kernel Comparison: Standard vs. FA2 vs. FA3 (FP16 &amp; FP8)</h2>
<table>
  <thead>
    <tr>
      <th>Kernel Architecture</th>
      <th>HBM Traffic</th>
      <th>H100 Throughput (% Peak)</th>
      <th>Scheduling Mechanism</th>
      <th>Hardware &amp; Precision Support</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Standard Unfused Attention</strong></td>
      <td><code>O(N<sup>2</sup>)</code> reads &amp; writes</td>
      <td>~50–120 TFLOPS (&lt;12%)</td>
      <td>Separate GEMM &rarr; Softmax &rarr; GEMM launches</td>
      <td>Any GPU; OOMs on long contexts</td>
    </tr>
    <tr>
      <td><strong>FlashAttention-2 (FP16)</strong></td>
      <td><code>O(N)</code> (tiling in SRAM)</td>
      <td>~330–350 TFLOPS (~35%)</td>
      <td>Synchronous warp tiling; Tensor &amp; SFU stall</td>
      <td>Ampere (sm_80), Ada (sm_89), Hopper</td>
    </tr>
    <tr>
      <td><strong>FlashAttention-3 (FP16/BF16)</strong></td>
      <td><code>O(N)</code> via async TMA</td>
      <td>~740–840 TFLOPS (~75–85%)</td>
      <td>Producer TMA + 2-warpgroup ping-pong WGMMA</td>
      <td>Hopper (sm_90a) &amp; Blackwell</td>
    </tr>
    <tr>
      <td><strong>FlashAttention-3 (FP8 + Hadamard)</strong></td>
      <td><code>O(N / 2)</code> bytes via TMA</td>
      <td>~1.2–1.3 PFLOPS (~60–65%)</td>
      <td>Async TMA + blockwise scaling + WHT outlier spread</td>
      <td>Hopper/Blackwell; 2.6x lower RMSE vs naive FP8</td>
    </tr>
  </tbody>
</table>

<h2>6. Practical Usage, PyTorch Integration &amp; Kernel Limitations</h2>
<p>In production training stacks (Megatron-Core, Torchtitan, PyTorch FlexAttention) and inference engines (vLLM, SGLang), FlashAttention-3 is invoked automatically on Hopper/Blackwell GPUs via <code>flash-attn-3</code> or FlashInfer backends when sequence lengths and head dimensions align cleanly (<code>head_dim</code> 64, 128, or 256):</p>

<pre><code># Verifying &amp; invoking FlashAttention-3 (Hopper sm_90a) in Python
import torch
from flash_attn_interface import flash_attn_func  # FA3 Hopper package

# q, k, v: [batch, seqlen, num_heads, head_dim] in bfloat16 or float8_e4m3fn
out = flash_attn_func(q, k, v, causal=True)  # Automatically uses TMA + ping-pong warpgroups</code></pre>

<p>Engineers should still watch for three real-world constraints. First, FlashAttention-3 targets <strong>prefill and training</strong> (high <code>N<sub>q</sub></code>); during batch-1 autoregressive decode where <code>N<sub>q</sub> = 1</code>, there isn't enough query work across SMs to saturate ping-pong warpgroups, so FlashDecoding / split-KV kernels parallelizing across the KV sequence dimension outperform standard FA3. Second, non-standard attention masks (complex document packing or arbitrary sliding-window/alibi rules) require block-sparse skip masks inside the inner loop to avoid wasting FLOPS on masked tiles. Third, on Blackwell (B200/GB200, <code>sm_100</code>), 5th-gen Tensor Cores introduce dedicated <strong>Tensor Memory (TMEM)</strong> alongside SMEM, allowing even larger <code>tcgen05.mma</code> accumulators without starving warpgroup registers—extending the exact asynchronous producer-consumer philosophy pioneered by FlashAttention-3 even further. For workloads scaling across multi-node clusters rather than a single SM, see how <a href="/tech/mixture-of-experts-moe-routing-load-balancing-vram-vs-dense-llm-explained">Mixture-of-Experts All-to-All fabrics</a> and <a href="/tech/unified-memory-architecture-apple-silicon-amd-strix-halo-vs-pcie-vram">unified memory architectures</a> shift the bottleneck from SM SRAM back out to interconnects.</p>
""",
    },
    {
        "id": 704,
        "slug": "mixture-of-experts-moe-routing-load-balancing-vram-vs-dense-llm-explained",
        "title": "Mixture-of-Experts (MoE) LLMs Explained: Routing, Load Balancing & VRAM vs. Dense Models",
        "metaTitle": "Mixture-of-Experts (MoE) LLMs: Routing, Load Balancing & VRAM",
        "metaDescription": "Mixture-of-Experts (MoE) LLMs explained: Top-K gating routers, shared experts, why 47B/13B decodes fast yet needs 47B VRAM, and All-to-All bottlenecks.",
        "metaKeywords": "mixture of experts moe llm explained, top k gating router load balancing, auxiliary loss free dynamic bias deepseek, moe vram vs active parameters, expert parallelism all to all nvlink, mixtral vs deepseek moe architecture, moe quantization awq fp8",
        "description": "Sparse Mixture-of-Experts (MoE) transformers decouple total knowledge capacity from per-token compute FLOPS by routing each token through only a tiny subset of specialized feed-forward sub-networks. This systems guide compares coarse Mixtral-style routing against DeepSeek fine-grained shared-expert designs, explaining why a 47B total / 13B active MoE model decodes near 13B dense speed at low batch sizes yet still demands full 47B VRAM capacity. You will also learn how auxiliary load-balancing loss versus auxiliary-loss-free dynamic bias routing prevents expert collapse, why All-to-All NVLink/InfiniBand fabrics bottleneck Expert Parallelism, and how to quantize MoE layers cleanly.",
        "excerpt": "How do frontier sparse Mixture-of-Experts models like DeepSeek-V3 and Mixtral pack hundreds of billions of parameters while running at the per-token speed of a much smaller dense LLM? By replacing monolithic feed-forward layers with learned Top-K gating routers that activate only two to eight specialized expert MLPs per token. Yet sparse activation carries sharp systems trade-offs: VRAM must still hold every inactive expert weight, naive routers collapse onto hot experts without dynamic load balancing, and distributed All-to-All communication can stall GPU clusters. Explore the exact routing math, VRAM budgets, interconnect bottlenecks, and quantization strategies powering modern MoE serving.",
        "publishedAt": "2026-12-09T08:25:00.000Z",
        "updatedAt": "2026-12-09T08:25:00.000Z",
        "category": CATEGORY,
        "tags": ["Mixture of Experts", "DeepSeek", "Mixtral", "LLM Architecture", "NVLink", "Quantization"],
        "author": ADITYA,
        "altImage": "Four-stage Sparse Mixture-of-Experts MoE pipeline showing Top-K gating router, auxiliary-loss-free load balancing, NVLink All-to-All expert dispatch, and weighted token aggregation",
        "svg_badge": "SPARSE MOE INTERNALS",
        "svg_title_1": "Mixture-of-Experts (MoE)",
        "svg_title_2": "Routing, Load & VRAM Math",
        "svg_sub_1": "Why sparse Top-K gating matches small dense FLOPS while requiring",
        "svg_sub_2": "full total VRAM, dynamic load balancing, and All-to-All fabrics.",
        "svg_cards": [
            {
                "title": "Sparse Routing",
                "sub": "Active vs Total Params",
                "b1": "Top-K selects 2-8 of N experts",
                "b2": "47B/13B decodes at ~13B speed",
                "b3": "VRAM must hold all 47B weights",
            },
            {
                "title": "Load Balancing",
                "sub": "Prevent Expert Collapse",
                "b1": "Classic aux loss hurts grads",
                "b2": "Loss-free bias updates top-k",
                "b3": "Shared experts catch basics",
            },
            {
                "title": "Expert Parallel",
                "sub": "All-to-All Bottlenecks",
                "b1": "NVLink/IB token dispatch",
                "b2": "Straggler skew stalls GPUs",
                "b3": "INT4/FP8 cuts routed VRAM",
            },
        ],
        "diagram_title": "Sparse MoE Routing & Expert Parallelism Pipeline",
        "diagram_subtitle": "How tokens traverse Top-K gating, dynamic load balancing, and NVLink All-to-All dispatch",
        "diagram_steps": [
            {
                "title": "1. Gating Router",
                "line1": "Compute x * W_g scores +",
                "line2": "dynamic bias, pick Top-K",
                "metric": "k << N Active Experts",
            },
            {
                "title": "2. All-to-All Send",
                "line1": "Dispatch token activations",
                "line2": "over NVLink / InfiniBand",
                "metric": "EP Comms Overhead",
            },
            {
                "title": "3. Grouped GEMM",
                "line1": "Shared + routed SwiGLU FFNs",
                "line2": "execute only active experts",
                "metric": "3-5x Lower FLOPS",
            },
            {
                "title": "4. Combine Output",
                "line1": "All-to-All return & weight",
                "line2": "sum by normalized gate prob",
                "metric": "Full 47B Knowledge",
            },
        ],
        "diagram_takeaway": "MoE cuts decode FLOPS via sparse routing, yet VRAM must still hold all expert weights.",
        "faq": [
            {
                "title": "If a 47B MoE model only activates 13B parameters per token, why does it still need VRAM for all 47B weights?",
                "description": "Because consecutive tokens in a sequence—and parallel requests in a batch—select completely different Top-K experts. The GPU cannot predict which experts the next token will route to without holding every expert's weight matrices resident in high-speed HBM/VRAM. Latency scales with active parameters (~13B) at small batch sizes, while memory capacity scales strictly with total parameters (47B)."
            },
            {
                "title": "What happens to MoE speed advantage at very large batch sizes?",
                "description": "At batch size 1, activating 2 of 8 experts touches only 25 percent of FFN weights. At batch size 128 or 256, tokens in the same batch collectively hit all 8 experts simultaneously, forcing the GPU to read 100 percent of the 47B weights from HBM in that single step. While per-token compute FLOPS still stay lower than a 47B dense model, the HBM memory-read advantage disappears at large batch sizes."
            },
            {
                "title": "How does auxiliary-loss-free load balancing improve over Switch Transformer auxiliary loss?",
                "description": "Classic auxiliary loss adds a differentiable penalty term to the training loss to force equal token distribution across experts, which creates a tug-of-war against the language modeling objective and degrades model quality. Auxiliary-loss-free balancing (pioneered in DeepSeek-V3) adds a non-differentiable per-expert bias b_i only during Top-K selection, dynamically decreasing b_i for overloaded experts without polluting backpropagation gradients."
            },
            {
                "title": "Why do DeepSeek-style MoE models use shared experts alongside fine-grained routed experts?",
                "description": "Common linguistic knowledge—such as punctuation rules, basic syntax, and frequent function words—is needed by almost every token. Without a dedicated shared expert that runs unconditionally on every token, multiple routed experts waste capacity duplicating the same foundational skills. Isolating universal knowledge in shared experts lets fine-grained routed experts specialize cleanly."
            },
            {
                "title": "Can you quantize MoE models aggressively without breaking the router?",
                "description": "Yes, provided you protect the sensitive layers. Routed expert FFN weights make up 85 to 95 percent of total parameters and tolerate INT4 (AWQ/GPTQ) or FP8 compression well. However, the linear gating router (W_g), normalization layers, and attention projections must remain in FP16/BF16 because small quantization jitter in gating logits can flip Top-K expert assignments catastrophically."
            }
        ],
        "html": r"""
<p class="lead">Dense transformers tie intelligence directly to inference cost: doubling parameter count from 14B to 28B doubles the matrix math and HBM bytes streamed for every single token. <strong>Sparse Mixture-of-Experts (MoE)</strong> architectures break that rigid scaling law by replacing monolithic feed-forward networks with dozens of smaller specialized sub-networks controlled by a learned <strong>Top-K gating router</strong>. In this architecture teardown, we explain coarse versus fine-grained shared-expert designs, why a <strong>47B total / 13B active</strong> model decodes like a 13B dense LLM yet still demands 47B VRAM, how <strong>auxiliary-loss-free dynamic bias</strong> prevents router collapse, and why <strong>All-to-All NVLink</strong> fabrics dominate distributed MoE serving.</p>

<h2>1. Inside the Sparse MoE Transformer Layer: Top-K Gating &amp; Fine-Grained Experts</h2>
<p>In a standard dense transformer block, self-attention is followed by a large SwiGLU feed-forward network (FFN) that accounts for roughly two-thirds of all parameters and FLOPS. An MoE layer leaves attention untouched (or pairs with compressed MLA attention as covered in our <a href="/tech/kv-cache-pagedattention-vllm-speculative-decoding-llm-latency-explained">KV-cache and MLA guide</a>) and replaces the single FFN with <em>N</em> parallel expert FFNs, <code>E<sub>1</sub>...E<sub>N</sub></code>, plus a tiny linear gating matrix <code>W<sub>g</sub> &isin; &Ropf;<sup>d &times; N</sup></code>.</p>
<p>For each incoming token representation <code>x</code>, the router multiplies <code>x &middot; W<sub>g</sub></code>, computes affinity probabilities (via Softmax or Sigmoid), selects only the <strong>Top-K</strong> highest-scoring experts, executes those <em>k</em> MLPs, and returns the probability-weighted sum:</p>

<pre><code># Sparse MoE Token Forward Pass (Top-K + Shared Expert Style)
logits = x @ W_g                                   # Shape: [tokens, N_routed]
scores = sigmoid(logits)                           # Or softmax(logits)
top_k_vals, top_k_idx = topk(scores + bias, k=K)   # Dynamic bias aids balance
weights = top_k_vals / top_k_vals.sum(dim=-1, keepdim=True)

y_shared = shared_expert(x)                        # Always active for all tokens
y_routed = sum(weights[:, i] * experts[top_k_idx[:, i]](x) for i in range(K))
output = y_shared + y_routed</code></pre>

<p>Early open-weight MoEs like <strong>Mixtral 8&times;7B</strong> used <strong>coarse-grained routing</strong>: 8 large experts per layer with <code>K = 2</code> active (46.7B total parameters, 12.9B active per token). Modern architectures such as <strong>DeepSeek-V2/V3</strong> and <strong>Qwen-MoE</strong> shifted to two major upgrades: <strong>fine-grained expert segmentation</strong> (splitting 8 large experts into 64 or 256 much narrower experts while raising <code>K = 6</code> or <code>8</code>, multiplying combinatorial specialization from <code>C(8,2) = 28</code> combinations to <code>C(256,8) &gt; 10<sup>14</sup></code>!) and <strong>1–2 always-on Shared Experts</strong> that absorb common syntax, punctuation, and universal knowledge so routed experts never waste capacity duplicating basics.</p>

<figure class="diagram-figure my-6">
  <img src="/posts/mixture-of-experts-moe-routing-load-balancing-vram-vs-dense-llm-explained-diagram.svg" alt="Four-stage Sparse Mixture-of-Experts MoE pipeline showing Top-K gating router, auxiliary-loss-free load balancing, NVLink All-to-All expert dispatch, and weighted token aggregation" width="1200" height="460" />
  <figcaption>Distributed MoE forward pass: Top-K gating routes tokens across GPU boundaries via All-to-All collectives, executes grouped SwiGLU GEMMs only on active weights, and sums weighted outputs.</figcaption>
</figure>

<h2>2. Active vs. Total Parameters: The VRAM vs. Decode Speed Paradox</h2>
<p>The single most misunderstood property of Mixture-of-Experts models is why <strong>compute speed scales with active parameters while memory capacity scales with total parameters</strong>:</p>
<ul>
  <li><strong>Why 47B/13B Decodes Like a 13B Dense Model (At Low Batch Sizes):</strong> During single-user or low-concurrency decode, generating one token streams only the attention layers plus the <code>K = 2</code> selected expert MLPs from HBM. Roughly <code>13B &times; 2 bytes = 26 GB</code> (FP16) or <code>~7 GB</code> (INT4) moves across the <a href="/tech/hbm3e-vs-gddr7-memory-bandwidth-ai-gpu-architecture-explained">HBM3e/GDDR7 memory bus</a> per token—delivering 3x–4x higher tokens/sec than a 47B dense model.</li>
  <li><strong>Why VRAM Still Demands All 47B Weights:</strong> Consecutive tokens ("The", "kernel", "panics") route to completely different experts, and you cannot stream multi-gigabyte expert weights across PCIe Gen5 at 64 GB/s mid-decode without stalling latency by 50x! All <code>47B</code> weights (~94 GB in FP16, ~26 GB in INT4) must sit permanently pinned in GPU VRAM (or high-bandwidth <a href="/tech/unified-memory-architecture-apple-silicon-amd-strix-halo-vs-pcie-vram">unified system memory</a>).</li>
  <li><strong>Why High-Batch Serving Loses the Bandwidth Edge:</strong> If you batch 128 concurrent users together, almost every expert gets at least a few tokens in that step. Your GPU must read <em>all 47B weights</em> from HBM to satisfy the batch—though arithmetic FLOPS per token remain at the 13B active level, making <strong>Grouped GEMM</strong> kernels critical for coalescing scattered token loads per expert.</li>
</ul>

<p>Notice the subtle catch during training and serving: early MoE frameworks enforced a fixed <strong>Expert Capacity Factor</strong> (<code>capacity = (tokens_per_batch / N) * C</code>, typically <code>C = 1.25</code>) to keep tensor shapes static on TPUs and XLA compilers. Whenever more than <code>capacity</code> tokens routed to a popular expert in one batch, excess tokens were simply <strong>dropped</strong>—their activations passed straight through the residual connection without touching any FFN, hurting reasoning accuracy on specialized code or math tokens! Modern GPU serving runtimes replace fixed-shape padding with <strong>dropless Grouped GEMM kernels</strong> (such as MegaBlocks and CUTLASS Grouped GEMM), packing variable-length token slices contiguously into one ragged kernel launch so zero tokens are ever dropped while Tensor Cores stay saturated.</p>

<pre><code># Memory &amp; Active Compute Sizing Check (Dense vs. MoE)
def moe_footprint(total_b, active_b, bytes_per_param=0.55):
    # bytes_per_param ~ 2.0 (FP16), 1.0 (FP8), 0.55 (INT4 + scales/BF16 router)
    vram_gb = total_b * bytes_per_param
    active_read_gb = active_b * bytes_per_param
    return round(vram_gb, 1), round(active_read_gb, 1)

print("Mixtral 8x7B INT4:", moe_footprint(46.7, 12.9, 0.55))   # (25.7 GB VRAM, 7.1 GB read/token)
print("DeepSeek-V3 FP8 :", moe_footprint(671.0, 37.0, 1.05))  # (704.6 GB VRAM, 38.9 GB read/token)</code></pre>

<h2>3. Preventing Router Collapse: Auxiliary Loss vs. Dynamic Bias Balancing</h2>
<p>Left unguided during pretraining, a Top-K router rapidly suffers from <strong>expert collapse</strong>: whichever two experts happen to initialize with slightly lower loss attract slightly more tokens, receive more gradient updates, improve faster, and soon capture 95% of all tokens while the remaining experts atrophy into dead weights. Worse, in distributed clusters, skewed routing overloads one GPU while seven others sit idle waiting at synchronization barriers.</p>
<p>Two distinct solutions handle load balancing:</p>
<ol>
  <li><strong>Differentiable Auxiliary Load-Balancing Loss (Switch Transformer / Mixtral):</strong> Training adds a penalty <code>L<sub>aux</sub> = &alpha; &middot; N &sum;<sub>i=1..N</sub> f<sub>i</sub> &middot; P<sub>i</sub></code>, where <code>f<sub>i</sub></code> is the fraction of tokens dispatched to expert <em>i</em> and <code>P<sub>i</sub></code> is the average router probability assigned to expert <em>i</em>. Choosing <code>&alpha;</code> creates an ugly compromise: too small lets experts collapse; too large forces the router to assign tokens sub-optimally just to satisfy balance quotas, hurting perplexity and benchmark accuracy.</li>
  <li><strong>Auxiliary-Loss-Free Dynamic Bias Routing (DeepSeek-V3):</strong> Instead of polluting backpropagation gradients with an auxiliary penalty, DeepSeek adds a <strong>non-differentiable scalar bias <code>b<sub>i</sub></code></strong> solely to the Top-K routing scores (<code>s<sub>i</sub> + b<sub>i</sub></code>) while keeping the final output weights computed from the unbiased <code>s<sub>i</sub></code>! After each training step, if expert <em>i</em> received more than the target average load, its bias drops slightly (<code>b<sub>i</sub> &larr; b<sub>i</sub> - &gamma;</code>); if underloaded, <code>b<sub>i</sub> &larr; b<sub>i</sub> + &gamma;</code> (where <code>&gamma; &approx; 0.001</code>). Because <code>b<sub>i</sub></code> has zero gradient, primary cross-entropy gradients stay pure while global token balance stabilizes cleanly without dropping tokens.</li>
</ol>

<h2>4. Expert Parallelism &amp; All-to-All NVLink / InfiniBand Bottlenecks</h2>
<p>Frontier MoE models like DeepSeek-V3 (671B total / 37B active) exceed the VRAM of any single 80 GB or 141 GB GPU, forcing <strong>Expert Parallelism (EP)</strong>—placing subsets of experts on different GPUs. Unlike Tensor Parallelism (which runs predictable <code>AllReduce</code> collectives), Expert Parallelism requires dynamic <strong><code>All-to-All</code> token dispatch and combine collectives</strong> twice per MoE layer.</p>
<p>Every GPU sends token activations over NVLink (intra-node, 900 GB/s on Hopper / 1,800 GB/s on Blackwell) or <a href="/tech/roce-v2-rdma-vs-tcp-congestion-control-bbr-ecn-datacenter-fabrics">InfiniBand / RoCEv2 RDMA fabrics</a> (inter-node, 400–800 Gbps per GPU) to whichever GPU hosts the chosen expert, then gathers outputs back. Two hardware hazards dominate EP latency:</p>
<ul>
  <li><strong>Straggler Synchronization Skew:</strong> Even a 15% imbalance across experts forces all GPUs in the EP group to stall waiting on the slowest GPU's grouped GEMM before the combine <code>All-to-All</code> can complete. Production serving clusters often apply <strong>redundant hot-expert replication</strong> (duplicating the top 5–10% busiest experts across multiple GPUs dynamically).</li>
  <li><strong>Communication-Compute Overlap:</strong> Because <code>All-to-All</code> latency can easily consume 30–50% of step time over InfiniBand, frameworks like DeepSeek's <strong>DualPipe</strong> and <strong>DeepEP</strong> overlap attention/dispatch communication of micro-batch A directly with MLP computation of micro-batch B using separate CUDA streams and SM warp-specialized RDMA kernels.</li>
</ul>

<h2>5. Dense vs. Coarse MoE vs. Fine-Grained MoE Architecture Comparison</h2>
<table>
  <thead>
    <tr>
      <th>Metric / Property</th>
      <th>Dense Transformer (e.g., 70B)</th>
      <th>Coarse MoE (e.g., Mixtral 8&times;7B)</th>
      <th>Fine-Grained + Shared MoE (DeepSeek-V3 Style)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Total vs. Active Params</strong></td>
      <td>70B total / 70B active (100%)</td>
      <td>46.7B total / 12.9B active (~27%)</td>
      <td>671B total / 37B active (~5.5%)</td>
    </tr>
    <tr>
      <td><strong>VRAM Requirement (FP16 / INT4)</strong></td>
      <td>~140 GB / ~38 GB</td>
      <td>~93 GB / ~25 GB</td>
      <td>~1.34 TB (FP8 ~671 GB) / ~350 GB</td>
    </tr>
    <tr>
      <td><strong>Single-User Decode Speed</strong></td>
      <td>Slowest (streams full 70B/token)</td>
      <td>~4x–5x faster than 47B dense</td>
      <td>Matches ~37B dense at low batch sizes</td>
    </tr>
    <tr>
      <td><strong>Load Balancing Mechanism</strong></td>
      <td>None required</td>
      <td>Differentiable auxiliary loss</td>
      <td>Auxiliary-loss-free dynamic bias <code>b<sub>i</sub></code></td>
    </tr>
    <tr>
      <td><strong>Primary Scaling Bottleneck</strong></td>
      <td>Training FLOPS &amp; single-token HBM</td>
      <td>VRAM capacity + EP All-to-All</td>
      <td>RDMA All-to-All skew &amp; NVLink domain size</td>
    </tr>
  </tbody>
</table>

<h2>6. MoE Quantization &amp; Serving Configuration Guidelines</h2>
<p>Because MoE parameters live overwhelmingly inside routed expert FFN matrices (often 88–95% of total bytes), MoE models benefit extraordinarily from mixed-precision quantization—yet punish naive uniform quantization harder than dense models (see our <a href="/tech/npu-quantization-int4-int8-fp16-gguf-mobile-llm-inference-explained">INT4/INT8/FP8 quantization guide</a>). Follow these hardware-verified rules when deploying MoE models in vLLM, SGLang, or llama.cpp:</p>
<ol>
  <li><strong>Never quantize the gating router (<code>W<sub>g</sub></code>) below FP16/BF16:</strong> A tiny 0.5% rounding error in router logits flips borderline Top-K selections across all 64+ layers, cascading into incoherent output. Always keep router weights, LayerNorms/RMSNorms, and embeddings in BF16/FP16.</li>
  <li><strong>Quantize routed experts to FP8 (E4M3) or INT4 (AWQ/W4A16/Q4_K_M):</strong> Routed experts tolerate 4-bit weight quantization remarkably well when calibrated over diverse domain samples—ensure your calibration dataset activates <em>every</em> expert sufficiently so unused experts don't get corrupted scaling factors!</li>
  <li><strong>Prefer Expert Parallelism + Data Parallelism over pure Tensor Parallelism at scale:</strong> Splitting tiny fine-grained expert matrices (e.g., hidden dim 2,048) across 8-way Tensor Parallelism slices columns down to 256-wide GEMMs that underutilize Tensor Cores. Combining Data Parallelism for attention with <code>--enable-expert-parallel</code> keeps grouped expert GEMMs wide and efficient:</li>
</ol>

<pre><code># Launching an MoE Model with Expert Parallelism + FP8 in vLLM
vllm serve deepseek-ai/DeepSeek-V3 \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --quantization fp8 \
  --max-num-seqs 256</code></pre>

<p>When deployed inside a single workstation rather than an NVLink DGX rack, remember the golden rule of MoE sizing: confirm that total quantized weights plus at least 15–20% headroom for PagedAttention KV blocks fit completely inside GPU VRAM or high-bandwidth <a href="/tech/unified-memory-architecture-apple-silicon-amd-strix-halo-vs-pcie-vram">Apple Silicon / Strix Halo unified memory</a>, because spilling cold experts over PCIe to slow DDR5 RAM destroys token generation speed instantly. Furthermore, monitor your batch concurrency carefully: if your workload is a high-QPS API server batching 128+ concurrent users, dense models or aggressively quantized FP8 MoEs with tensor+expert parallelism win on throughput-per-dollar, whereas single-user coding assistants running on 64–128 GB workstations experience huge interactive responsiveness gains from sparse MoE architectures because per-token HBM/LPDDR5X weight streaming drops by 3x to 6x.</p>
""",
    },
    {
        "id": 705,
        "slug": "vector-databases-hnsw-pq-diskann-approximate-nearest-neighbor-explained",
        "title": "Vector Databases Explained: HNSW, IVF-PQ, Binary Quantization & DiskANN Internals",
        "metaTitle": "Vector Databases: HNSW, IVF-PQ, Binary Quantization & DiskANN",
        "metaDescription": "How billion-scale vector databases deliver sub-10ms ANN search: HNSW graph parameters (M, efSearch), IVF-PQ 32x compression, binary rescoring, and NVMe DiskANN.",
        "metaKeywords": "vector databases hnsw explained, ivf pq product quantization math, diskann vamana nvme io_uring, approximate nearest neighbor ann recall, binary quantization rescoring rag, hnsw memory usage formula, qdrant milvus pgvector internals",
        "description": "Exact brute-force nearest-neighbor search collapses at billion-scale embeddings because scanning 1536-dimensional FP32 vectors across terabytes of RAM takes seconds per query. This systems deep dive explains how modern vector databases achieve sub-10ms Approximate Nearest Neighbor (ANN) retrieval for RAG and semantic search. You will inspect Hierarchical Navigable Small World (HNSW) multi-layer skip-list graph traversal and memory math, Inverted File Product Quantization (IVF-PQ) with Asymmetric Distance Computation cutting footprints by 32x, int8 and binary quantization oversampling rescoring, and Microsoft DiskANN Vamana graphs reading 4 KB NVMe sectors via O_DIRECT and io_uring.",
        "excerpt": "Scanning 100 million 1536-dimensional FP32 embeddings with brute-force cosine similarity burns over 600 GB of RAM and takes hundreds of milliseconds per query. Modern vector engines like Qdrant, Milvus, Vespa, and pgvector solve this scaling wall using Approximate Nearest Neighbor algorithms that trade negligible recall for sub-10ms p99 query latency. Learn the exact graph math behind HNSW (M, efConstruction, efSearch), how IVF-PQ Voronoi centroids and lookup tables compress vectors 32x, why two-stage binary rescoring preserves 98 percent accuracy, and how DiskANN moves billion-vector Vamana graphs onto NVMe SSDs using O_DIRECT and io_uring.",
        "publishedAt": "2026-12-09T08:15:00.000Z",
        "updatedAt": "2026-12-09T08:15:00.000Z",
        "category": CATEGORY,
        "tags": ["Vector Databases", "HNSW", "DiskANN", "Product Quantization", "RAG", "io_uring"],
        "author": ADITYA,
        "altImage": "Four-stage vector database ANN search architecture comparing HNSW upper-layer coarse routing, IVF-PQ codebook lookups, NVMe DiskANN Vamana hops, and exact FP32 oversampled rescoring",
        "svg_badge": "VECTOR SEARCH ENGINES",
        "svg_title_1": "Vector DB ANN Internals",
        "svg_title_2": "HNSW, IVF-PQ & DiskANN",
        "svg_sub_1": "How proximity graphs, 32x Product Quantization, and NVMe Vamana indexes",
        "svg_sub_2": "deliver sub-10ms billion-scale RAG lookups without terabytes of DRAM.",
        "svg_cards": [
            {
                "title": "HNSW Graphs",
                "sub": "Skip-List Small World",
                "b1": "Multi-layer O(log N) hops",
                "b2": "Tune M, efConstruction, efSearch",
                "b3": "High RAM: vectors + 8*M edges",
            },
            {
                "title": "IVF-PQ & Binary",
                "sub": "32x-64x Compression",
                "b1": "PQ subvector LUTs via ADC",
                "b2": "SQ8 int8 keeps ~99% recall",
                "b3": "Binary POPCNT + top-k rescore",
            },
            {
                "title": "DiskANN Vamana",
                "sub": "NVMe SSD + io_uring",
                "b1": "Single flat graph cuts IOPS",
                "b2": "PQ codes in RAM; FP32 on SSD",
                "b3": "O_DIRECT + io_uring <10ms p99",
            },
        ],
        "diagram_title": "Billion-Scale ANN Vector Search: Memory vs. NVMe DiskANN Pipeline",
        "diagram_subtitle": "Compressed RAM navigation plus oversampled SSD exact rescoring for sub-10ms RAG",
        "diagram_steps": [
            {
                "title": "1. Coarse Entry",
                "line1": "Traverse HNSW top layers",
                "line2": "or probe IVF centroids",
                "metric": "O(log N) Candidate Set",
            },
            {
                "title": "2. Compressed Scan",
                "line1": "Score PQ LUTs or 1-bit",
                "line2": "Hamming POPCNT in L3 cache",
                "metric": "32x Smaller Footprint",
            },
            {
                "title": "3. Async SSD Fetch",
                "line1": "DiskANN issues O_DIRECT +",
                "line2": "io_uring 4KB sector reads",
                "metric": "10x Lower RAM Cost",
            },
            {
                "title": "4. Exact Rescore",
                "line1": "Re-rank top 4*k results",
                "line2": "with full FP16/FP32 vectors",
                "metric": "97-99% Recall <10ms",
            },
        ],
        "diagram_takeaway": "Keep compact PQ/binary codes in RAM and rescore exact FP32 vectors from NVMe on demand.",
        "faq": [
            {
                "title": "Why does HNSW consume significantly more RAM than the raw embedding vectors alone?",
                "description": "In addition to storing every raw FP32 vector (6,144 bytes for 1,536 dimensions), HNSW stores adjacency edge lists for every node across layers. Layer 0 stores up to 2*M neighbor IDs (each a 4-byte or 8-byte integer), plus upper layers and alignment padding. For M = 16 or 32, graph edges and allocator overhead add 150 to 300+ bytes per vector, pushing 100M 1536-dim vectors past 650 GB of DRAM."
            },
            {
                "title": "What is the difference between efConstruction and efSearch in HNSW?",
                "description": "efConstruction controls the dynamic candidate queue size during index build time—higher values create cleaner, better-connected small-world graphs at the cost of slower indexing, without increasing query RAM. efSearch controls the beam width during live queries—you can raise efSearch per query to boost recall from 92 percent to 99 percent in exchange for proportionally more distance evaluations and latency."
            },
            {
                "title": "How does IVF-PQ cut vector memory by 32x while preserving useful distance ranking?",
                "description": "IVF partitions vectors into coarse Voronoi cells so queries search only nprobe nearby cells. Product Quantization (PQ) splits a 1536-dim vector into M subvectors (for example, 96 chunks of 16 dims), replacing each chunk with a 1-byte centroid ID (96 bytes total—a 64x reduction over 6,144-byte FP32). Using Asymmetric Distance Computation, the query stays uncompressed and builds a tiny 96x256 lookup table so every candidate distance requires only 96 table additions."
            },
            {
                "title": "Why is Microsoft DiskANN faster on NVMe SSDs than memory-mapping HNSW with mmap?",
                "description": "Standard HNSW relies on random pointer-chasing hops across sparse upper layers and scattered Layer-0 neighbor lists, triggering dozens of synchronous 4 KB OS page-fault stalls under mmap. DiskANN uses a single flat Vamana graph with long-range alpha-RNG edges, keeps PQ codes in RAM for cheap beam search, co-locates each vector with its neighbor list inside one 4 KB SSD sector, and batches async O_DIRECT reads via io_uring."
            },
            {
                "title": "When does Binary Quantization work well for embeddings, and when does it fail?",
                "description": "Binary Quantization (1 bit per dimension via sign bit) works remarkably well on high-dimensional (1024–3072 dim), zero-centered dense embeddings like OpenAI text-embedding-3-large when paired with 4x to 10x oversampling and exact FP16/FP32 rescoring. It struggles on low-dimensional vectors (<256 dims) or heavily skewed unnormalized embeddings where discarding magnitude destroys ranking."
            }
        ],
        "html": r"""
<p class="lead">Brute-force exact nearest-neighbor search collapses rapidly once semantic search or Retrieval-Augmented Generation (RAG) scales past ten million embeddings: scanning one billion 1,536-dimensional FP32 vectors consumes over <strong>6.14 TB of memory bandwidth per query</strong>. Modern vector databases bypass that wall using <strong>Approximate Nearest Neighbor (ANN)</strong> indexes that trade 1–3% recall for sub-10ms tail latency. In this systems architecture guide, we unpack <strong>HNSW</strong> skip-list graph traversal and RAM math, <strong>IVF-PQ</strong> Voronoi centroids and 32x Asymmetric Distance Computation, <strong>int8/binary quantization rescoring</strong>, and Microsoft <strong>DiskANN</strong> Vamana graphs streaming over <strong>NVMe SSDs</strong> via <code>O_DIRECT</code> and <code>io_uring</code>.</p>

<h2>1. HNSW (Hierarchical Navigable Small World): Multi-Layer Graph Traversal</h2>
<p><strong>HNSW</strong> (Malkov &amp; Yashunin) combines a classic probabilistic <strong>skip list</strong> with <strong>Navigable Small World (NSW)</strong> proximity graphs. Instead of checking millions of vectors, HNSW builds stacked graph layers where Layer 0 holds every vector linked to dense nearby neighbors, and each higher layer samples exponentially fewer nodes linked by long-range highway edges.</p>
<p>A query enters at a fixed entry point on the sparse top layer and greedily hops toward the neighbor closest to the query vector until hitting a local minimum. It then drops down one layer using that node as its new entry point, repeating until reaching Layer 0, where a bounded best-first beam search collects the final top-<em>k</em> candidates.</p>
<p>Three tunable parameters govern HNSW's recall-memory-latency triangle:</p>
<ul>
  <li><strong><code>M</code> (Max edges per node, typically 16–48):</strong> Controls graph connectivity. Upper layers store up to <code>M</code> bidirectional links; Layer 0 stores <code>2 * M</code> links. Raising <code>M</code> improves recall on clustered or high-dimensional data but increases RAM linearly and slows index writes.</li>
  <li><strong><code>efConstruction</code> (Build-time beam width, typically 100–400):</strong> Sets how many candidate neighbors are evaluated while inserting each new vector. Higher values build tighter graphs with zero query-time RAM penalty, at the cost of slower ingestion.</li>
  <li><strong><code>efSearch</code> (Query-time priority queue size, &ge; <code>k</code>):</strong> Controls how deeply Layer 0 explores before terminating. Raising <code>efSearch</code> dynamically at query time pushes recall from ~92% to ~99% at proportionally higher CPU distance checks.</li>
</ul>

<pre><code># Exact HNSW DRAM Footprint Estimation (Uncompressed FP32)
# 100 Million vectors, D = 1536 dims, M = 32, 4-byte node IDs
raw_vectors_bytes = 100_000_000 * (1536 * 4)        # 614.4 GB (6,144 B/vec)
graph_links_bytes = 100_000_000 * (2 * 32 * 4)      # 25.6 GB  (Layer 0 edges, + upper layers ~2 GB)
# Total: ~642+ GB pure DRAM before metadata, payloads, or delete tombstones!</code></pre>

<p>Notice the severe operational catch of pure HNSW: in-place deletes cannot simply remove a node without severing critical routing bridges. Vector engines mark deleted IDs with <strong>tombstones</strong> and skip them during traversal until background segment compaction (analogous to <a href="/tech/lsm-trees-rocksdb-compaction-write-amplification-vs-btree-explained">LSM-tree compaction</a>) rebuilds clean graphs.</p>

<figure class="diagram-figure my-6">
  <img src="/posts/vector-databases-hnsw-pq-diskann-approximate-nearest-neighbor-explained-diagram.svg" alt="Four-stage vector database ANN search architecture comparing HNSW upper-layer coarse routing, IVF-PQ codebook lookups, NVMe DiskANN Vamana hops, and exact FP32 oversampled rescoring" width="1200" height="460" />
  <figcaption>Modern hybrid ANN retrieval: coarse graph or IVF entry narrows the search space, compressed PQ/Binary scans run inside CPU L3 cache, and DiskANN fetches exact vectors on demand.</figcaption>
</figure>

<h2>2. IVF-PQ: Voronoi Partitioning &amp; 32x Product Quantization Math</h2>
<p>When 640+ GB of DRAM blows past cluster budgets, <strong>Inverted File + Product Quantization (IVF-PQ)</strong> shrinks vector storage by 32x to 64x. First, <strong>IVF</strong> runs <em>k</em>-means clustering across a sample of the dataset to create <code>nlist</code> coarse <strong>Voronoi cells</strong> (for example, 65,536 centroids for 100M vectors). Each vector is assigned to its nearest centroid's inverted list. At query time, the engine compares the query against the 65,536 centroids and scans only the closest <code>nprobe</code> cells (e.g., 32–128 cells), pruning 99% of the dataset immediately.</p>
<p>Second, <strong>Product Quantization (PQ)</strong> compresses each <code>D = 1,536</code>-dimensional vector inside those lists by slicing it into <code>m</code> equal subvectors (say <code>m = 96</code> subvectors of 16 floats each, or <code>m = 192</code> subvectors of 8 floats). For each subspace independently, PQ trains a 256-centroid codebook—meaning every 16-float chunk maps to a single <strong>1-byte centroid ID (0–255)</strong>! That compresses a 6,144-byte FP32 vector down to <strong>192 bytes (32x compression)</strong> or <strong>96 bytes (64x compression)</strong>.</p>
<p>Crucially, IVF-PQ evaluates distances without decompressing database vectors using <strong>Asymmetric Distance Computation (ADC)</strong>:</p>
<ol>
  <li>At query start, slice the uncompressed query <code>q</code> into <code>m</code> subvectors and precompute its exact squared Euclidean distance against all 256 centroids in each subspace, filling a tiny <code>m &times; 256</code> lookup table (<code>192 &times; 256 &times; 4 = 196 KB</code>—fitting entirely inside CPU L2 cache!).</li>
  <li>For every compressed database vector <code>[c<sub>1</sub>, c<sub>2</sub>, ..., c<sub>m</sub>]</code> inside the probed Voronoi cells, compute its approximate distance using just <code>m</code> cache-resident table additions: <code>dist &approx; &sum;<sub>j=1..m</sub> LUT[j][c<sub>j</sub>]</code>—eliminating floating-point vector multiplications altogether.</li>
</ol>

<h2>3. Scalar (SQ8) &amp; Binary Quantization With Two-Stage Rescoring</h2>
<p>PQ introduces noticeable recall loss (often dropping top-10 recall to 75–85% unless oversampled) because subvector clustering distorts fine geometry. Modern engines like Qdrant, Milvus, and Weaviate increasingly favor <strong>Scalar Quantization (SQ8 / <code>int8</code>)</strong> and <strong>Binary Quantization (BQ)</strong> paired with a <strong>two-stage oversample-and-rescore</strong> pipeline:</p>
<ul>
  <li><strong>Scalar Quantization (SQ8):</strong> Maps each float dimension linearly into an 8-bit integer (<code>[-128, 127]</code>) using per-dimension or per-vector min/max quantiles. That cuts RAM by <strong>4x</strong> (6,144 B &rarr; 1,536 B), enables blazing-fast AVX-512 / NEON integer SIMD dot products, and retains <strong>98–99% recall</strong> with minimal rescoring.</li>
  <li><strong>Binary Quantization (1-bit BQ):</strong> Thresholds every coordinate to its sign bit (<code>&gt; 0 &rarr; 1</code>, <code>&le; 0 &rarr; 0</code>), compressing a 1,536-dim FP32 vector into just <strong>192 bytes (32x smaller)</strong>! Similarity collapses into bitwise <code>XOR</code> + CPU hardware <code>POPCNT</code> (<code>VPOPCNTDQ</code> on AVX-512), scoring tens of millions of vectors per second per core.</li>
  <li><strong>Oversampling + Exact Rescoring:</strong> Because 1-bit BQ alone loses magnitude precision, the engine fetches <code>oversample &times; k</code> candidates (typically <code>4k</code> to <code>10k</code>, e.g., top 400 for <code>k = 10</code>) using ultra-cheap BQ/PQ codes in RAM, then loads full FP16/FP32 vectors for just those 400 IDs from NVMe SSD or memory-mapped pages to compute exact cosine rankings—restoring <strong>96–99% recall</strong> in under 2 ms!</li>
</ul>

<h2>4. Microsoft DiskANN: Escaping Pure-RAM Cost Walls on NVMe SSDs</h2>
<p>What happens if you simply put a standard HNSW graph on disk via Linux <code>mmap()</code>? Latency explodes into tens or hundreds of milliseconds! HNSW traverses multiple random layers and scattered Layer-0 neighbor nodes; each pointer hop across cold pages triggers a synchronous OS kernel page fault, stalling the search thread for ~60–100 &mu;s per NVMe read across 50+ serial hops.</p>
<p><strong>Microsoft DiskANN</strong> (Subramanya et al.) re-architects graph search specifically around NVMe SSD geometry and Linux asynchronous I/O:</p>
<ol>
  <li><strong>Vamana Single-Layer Graph:</strong> Rather than HNSW's multi-layer hierarchy, DiskANN builds one flat <strong>Vamana graph</strong> using an <code>&alpha;</code>-RNG (Relative Neighborhood Graph) pruning rule (<code>&alpha; &approx; 1.2</code>). Pruning keeps both tight local links and long-range shortcuts in the same single layer, slashing the number of serial hop rounds needed to converge.</li>
  <li><strong>PQ Codes in RAM + Aligned 4 KB SSD Layout:</strong> DiskANN stores lightweight PQ-compressed vectors (~64 bytes per vector, just ~6.4 GB for 100M vectors!) permanently in DRAM for fast in-memory hop scoring, while packing each full FP32 vector <em>together with its complete adjacency neighbor list</em> contiguously inside a single <strong>4 KB aligned NVMe sector</strong> on disk. Fetching one node yields both its exact coordinates and its next hop IDs in one I/O!</li>
  <li><strong>Async Beam Search via <code>O_DIRECT</code> &amp; <code>io_uring</code>:</strong> Instead of expanding one node at a time or letting the OS page cache thrash RAM, DiskANN maintains a beam width <em>W</em> (e.g., 4–8 frontier nodes simultaneously), bypassing the kernel page cache with <code>O_DIRECT</code> and submitting batched asynchronous NVMe reads over <a href="/tech/io-uring-linux-async-syscall-ring-buffers-vs-epoll-explained">Linux io_uring submission/completion rings</a>. Even on a single enterprise Gen4/Gen5 NVMe drive capable of 1M+ random 4K IOPS (see <a href="/tech/pcie-5-vs-pcie-4-lanes-directstorage-gpu-nvme-bottlenecks">PCIe Gen5 NVMe performance limits</a>), DiskANN serves 1 billion vectors at <strong>&lt;5–10 ms latency with &gt;95% recall</strong> at 1/10th the server RAM cost.</li>
</ol>

<pre><code># Conceptual DiskANN Beam Search Loop Over io_uring + O_DIRECT
# Keeps PQ lookup distances in RAM; issues batched 4KB SSD reads for top W frontier nodes
frontier = [medoid_id]
visited = set(frontier)
while unexpanded_in_beam(frontier, width=W):
    batch_ids = next_W_unexpanded(frontier, width=W)
    # Single async io_uring_submit() fetches W x 4KB aligned SSD pages in parallel
    pages = io_uring_pread_direct(nvme_fd, offsets=[nid * 4096 for nid in batch_ids])
    for nid, page in zip(batch_ids, pages):
        exact_vec, neighbor_ids = unpack_4kb_sector(page)
        exact_scores[nid] = dot(query, exact_vec)
        # Rank unseen neighbors cheaply via in-RAM PQ lookup table without SSD reads
        candidates = [(pq_adc_dist(nbr), nbr) for nbr in neighbor_ids if nbr not in visited]
        frontier.update_beam(candidates, limit=L_search)</code></pre>

<h2>5. Vector Index Comparison: HNSW vs. IVF-PQ vs. Binary + Rescore vs. DiskANN</h2>
<table>
  <thead>
    <tr>
      <th>Index Architecture</th>
      <th>Memory Compression</th>
      <th>RAM for 100M &times; 1536d</th>
      <th>Typical p99 Latency</th>
      <th>Best Production Fit</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>HNSW (FP32)</strong></td>
      <td>1x (plus ~260 B/vec edges)</td>
      <td>~645 GB DRAM</td>
      <td>1–4 ms</td>
      <td>Sub-5ms SLA under 20M vectors; high QPS</td>
    </tr>
    <tr>
      <td><strong>HNSW + SQ8 (int8)</strong></td>
      <td>~3.5x total reduction</td>
      <td>~185 GB DRAM</td>
      <td>1.5–5 ms</td>
      <td>Default sweet spot for Qdrant/Milvus/pgvector</td>
    </tr>
    <tr>
      <td><strong>IVF-PQ (96-byte)</strong></td>
      <td>32x–64x vector compression</td>
      <td>~12–20 GB DRAM</td>
      <td>4–12 ms</td>
      <td>Memory-constrained clusters; GPU cuVS acceleration</td>
    </tr>
    <tr>
      <td><strong>Binary (BQ) + Disk Rescore</strong></td>
      <td>32x in RAM + SSD FP32</td>
      <td>~20 GB DRAM + SSD</td>
      <td>3–8 ms</td>
      <td>High-dim (&ge;1024d) OpenAI/Cohere RAG embeddings</td>
    </tr>
    <tr>
      <td><strong>DiskANN (Vamana + PQ)</strong></td>
      <td>~64x PQ in RAM + 4K SSD</td>
      <td>~8–15 GB DRAM + NVMe</td>
      <td>5–12 ms</td>
      <td>100M–1B+ vectors per node on fast Gen4/Gen5 NVMe</td>
    </tr>
  </tbody>
</table>

<h2>6. Filtered ANN Pitfalls &amp; Practical Tuning Checklist</h2>
<p>Real-world RAG queries rarely run pure vector search—they attach metadata filters like <code>tenant_id = 42 AND year &gt;= 2025</code>. Naive <strong>post-filtering</strong> fetches top-<em>k</em> vectors first and discards non-matching rows afterward, often returning zero results when filters match &lt;5% of rows. Conversely, naive <strong>pre-filtering</strong> breaks HNSW graph connectivity because masked-out nodes turn into impassable holes in Layer 0! Production engines use <strong>filtered HNSW / ACORN-style two-hop expansion</strong> (stepping through masked nodes to inspect their unmasked neighbors) or dynamically switch to brute-force SIMD scans whenever metadata selectivity drops below ~1–2%.</p>

<pre><code># Example Qdrant / HNSW Hybrid Tuning Parameters (100M-Scale Ready)
{
  "hnsw_config": { "m": 32, "ef_construct": 200, "on_disk": true },
  "quantization_config": {
    "binary": { "always_ram": true }   # Keep 1-bit codes pinned in RAM; rescore top-k*4 from NVMe
  },
  "search_params": { "hnsw_ef": 128, "quantization": { "rescore": true, "oversampling": 3.0 } }
}</code></pre>

<p>Whenever sizing a vector cluster, benchmark recall against exact brute-force ground truth on your actual production queries—synthetic random uniform vectors behave completely differently from real clustered LLM embeddings. And if your workload pairs RAG vector retrieval directly with local LLM generation on the same host, remember that vector search competes for DRAM capacity and memory bandwidth unless offloaded onto NVMe via DiskANN or partitioned cleanly inside <a href="/tech/cxl-compute-express-link-memory-pooling-pcie-cache-coherency-explained">CXL pooled memory</a>.</p>
""",
    },
    {
        "id": 706,
        "slug": "unified-memory-architecture-apple-silicon-amd-strix-halo-vs-pcie-vram",
        "title": "Unified Memory Architecture (UMA): Apple Silicon & AMD Strix Halo vs. PCIe GPU VRAM",
        "metaTitle": "Unified Memory (Apple Silicon & Strix Halo) vs PCIe GPU VRAM",
        "metaDescription": "Apple M4 Max/Ultra & AMD Strix Halo Unified Memory vs PCIe GPU VRAM: zero-copy shared pointers, 70B local LLM speeds, prefill TFLOPS, and OS wired limits.",
        "metaKeywords": "unified memory architecture explained, apple silicon m4 max vs rtx 5090 llm, amd strix halo ryzen ai max 395, zero copy shared virtual memory vs pcie dma, local 70b llm unified memory speed, pcie gen5 bandwidth bottleneck vs uma, sysctl iogpu wired_limit_mb",
        "description": "Unified Memory Architecture (UMA) lets CPUs, GPUs, and NPUs share a single wide, high-capacity LPDDR5X pool with zero-copy virtual pointers—enabling laptops and mini-PCs to load massive 70B to 405B LLMs at modest power. This hardware architecture comparison pits Apple Silicon (M4 Max and M4 Ultra up to 819 GB/s) and AMD Ryzen AI Max+ Strix Halo (256-bit 256 GB/s LPDDR5X) against discrete PCIe Gen5 x16 GPUs backed by GDDR7 or HBM3e VRAM. We examine zero-copy page tables versus PCIe DMA transfers, why UMA excels at bandwidth-bound token decode yet lags dramatically in compute-bound prompt prefill, and how OS memory-wiring limits work.",
        "excerpt": "How does a compact Mac Studio or Strix Halo mini-PC effortlessly run a 70B or 405B language model at 100 watts while a flagship discrete gaming GPU chokes at 24 or 32 GB of VRAM? The secret lies in Unified Memory Architecture: ultra-wide 256-bit to 1024-bit on-package LPDDR5X buses wired coherently to both CPU and GPU without PCIe bottlenecks. Yet UMA carries a sharp engineering catch: while wide LPDDR5X handles memory-bound token decoding surprisingly well, lower GPU TFLOPS leave long-context prompt prefill dramatically slower than discrete NVIDIA GPUs. Explore the bus math, zero-copy page tables, and thermal physics.",
        "publishedAt": "2026-12-09T08:05:00.000Z",
        "updatedAt": "2026-12-09T08:05:00.000Z",
        "category": CATEGORY,
        "tags": ["Unified Memory", "Apple Silicon", "Strix Halo", "GPU VRAM", "PCIe 5.0", "Local LLM"],
        "author": ADITYA,
        "altImage": "Four-stage architecture comparison between coherent zero-copy Unified Memory Architecture (Apple M4 Ultra and AMD Strix Halo) and discrete PCIe Gen5 GPU DMA VRAM transfers",
        "svg_badge": "UNIFIED MEMORY VS VRAM",
        "svg_title_1": "Unified Memory (UMA) vs",
        "svg_title_2": "Discrete PCIe GPU VRAM",
        "svg_sub_1": "How Apple M4 Max/Ultra & AMD Strix Halo share 128-512 GB zero-copy RAM,",
        "svg_sub_2": "why 70B LLMs decode cleanly, and where prefill TFLOPS still fall behind.",
        "svg_cards": [
            {
                "title": "Zero-Copy UMA",
                "sub": "Shared Physical DRAM",
                "b1": "CPU/GPU share 1 page table",
                "b2": "No PCIe DMA cudaMemcpy stall",
                "b3": "128-512 GB model capacity",
            },
            {
                "title": "UMA Bandwidth",
                "sub": "Apple M4 & Strix Halo",
                "b1": "Strix Halo: 256-bit 256 GB/s",
                "b2": "M4 Max: 546 GB/s LPDDR5X",
                "b3": "M4 Ultra: 819 GB/s (512 GB)",
            },
            {
                "title": "Prefill Deficit",
                "sub": "Discrete GPU Advantage",
                "b1": "RTX 5090: 1,792 GB/s GDDR7",
                "b2": "5-15x faster prefill TFLOPS",
                "b3": "HBM3e hits 4.8 TB/s @ 700W",
            },
        ],
        "diagram_title": "Unified Memory Architecture (UMA) vs. Discrete PCIe GPU Data Path",
        "diagram_subtitle": "Zero-copy coherent shared pointers on Apple/AMD SoCs vs PCIe Gen5 DMA VRAM copies",
        "diagram_steps": [
            {
                "title": "1. Tokenize on CPU",
                "line1": "UMA writes prompt tensors",
                "line2": "to shared DRAM pages once",
                "metric": "Zero Buffer Copy",
            },
            {
                "title": "2. Coherent Hand-off",
                "line1": "UMA passes pointer via MMU;",
                "line2": "Discrete runs PCIe Gen5 DMA",
                "metric": "64 GB/s PCIe Wall",
            },
            {
                "title": "3. Prompt Prefill",
                "line1": "Discrete Tensor Cores crush",
                "line2": "UMA on compute-heavy GEMMs",
                "metric": "5-15x Faster TTFT",
            },
            {
                "title": "4. 70B+ Decode",
                "line1": "UMA streams huge models at",
                "line2": "100W; PCIe spills crash FPS",
                "metric": "128-512 GB Capacity",
            },
        ],
        "diagram_takeaway": "UMA wins on capacity-per-watt and 70B+ decode; discrete GPUs dominate heavy prefill.",
        "faq": [
            {
                "title": "How can an Apple M4 Ultra or AMD Strix Halo load a 70B or 405B LLM that crashes a 32GB RTX 5090?",
                "description": "Discrete consumer GPUs cap onboard GDDR7/GDDR6X VRAM at 16 to 32 GB because wide clamshell traces and heat density constrain PCB layout; exceeding 32 GB forces layer offloading across PCIe to DDR5 RAM at ~64 GB/s, cratering speed. UMA SoCs wire 128 GB to 512 GB of LPDDR5X directly into a shared coherent pool accessible by the GPU at 256 to 819 GB/s."
            },
            {
                "title": "Why is prompt prefill (Time-to-First-Token) much slower on Apple Silicon and Strix Halo than on discrete NVIDIA GPUs?",
                "description": "Prompt prefill is compute-bound (FLOPS-limited), not memory-bandwidth-bound. An RTX 4090 or 5090 delivers 165 to 419+ FP16/BF16 Tensor TFLOPS, whereas an M4 Max (~54 TFLOPS FP16) or Ryzen AI Max+ 395 Strix Halo (~59 TFLOPS FP16) packs far fewer matrix execution units inside a sub-140W laptop/mini-PC thermal envelope, making 32K-token prefill 4x to 12x slower."
            },
            {
                "title": "What does zero-copy memory actually mean in Metal and ROCm UMA?",
                "description": "In discrete PCIe setups, CPU system RAM and GPU VRAM occupy separate physical memory chips, requiring explicit DMA copies (cudaMemcpy) over the PCIe bus or slow uncached PCIe BAR reads. In UMA, CPU and GPU share one physical LPDDR5X bank and coherent page tables—passing a tensor from CPU preprocessing to GPU shaders requires only handing over a virtual pointer without copying a single byte."
            },
            {
                "title": "How much unified memory can macOS and Linux/Windows allocate to the GPU on M4 and Strix Halo?",
                "description": "By default, macOS limits wired GPU allocations to ~66–75 percent of total RAM, which engineers can raise safely up to ~85–90 percent via sudo sysctl iogpu.wired_limit_mb. On AMD Strix Halo (Ryzen AI Max+ 395), Windows Adrenalin Variable Graphics Memory or BIOS UMA carving allows assigning up to 96 GB of a 128 GB system to dedicated GPU VRAM, while Linux ROCm/Vulkan can address nearly the entire GTT/TTM pool dynamically."
            },
            {
                "title": "Does unified memory solve multi-user cloud LLM serving better than discrete HBM3e GPUs?",
                "description": "No. While UMA excels for single-user or low-concurrency workstation inference at 60–140 watts, cloud data-center serving runs huge continuous batches (64–256+ users) that demand both 3.3–4.8 TB/s HBM3e bandwidth and 1,000+ TFLOPS of FP8 Tensor Core math—roughly 6x to 20x higher compute and bandwidth density per chip than client LPDDR5X UMA."
            }
        ],
        "html": r"""
<p class="lead">Discrete gaming and workstation GPUs hit a hard capacity wall at 16 GB to 32 GB of VRAM, forcing massive 70B or 405B language models either onto multi-thousand-dollar data-center accelerators or across sluggish PCIe spills into DDR5 system RAM. <strong>Unified Memory Architecture (UMA)</strong> flips that hardware topology upside down: <strong>Apple Silicon</strong> (M4 Max and M4 Ultra) and <strong>AMD Ryzen AI Max+ Strix Halo</strong> wire 128 GB to 512 GB of ultra-wide <strong>LPDDR5X</strong> coherently to CPU, GPU, and NPU simultaneously. Here is the engineering comparison of zero-copy shared virtual memory versus discrete <strong>PCIe Gen5 VRAM</strong>, decode bandwidth versus prefill TFLOPS, and OS page-table tuning.</p>

<h2>1. Physical Bus Topology: Wide On-Package LPDDR5X vs. PCIe + GDDR7/HBM3e</h2>
<p>In a traditional x86 workstation, memory is split across two physically isolated islands. The CPU connects to dual-channel DDR5 DIMMs (~85–100 GB/s), while the discrete GPU owns ultra-fast soldered <a href="/tech/hbm3e-vs-gddr7-memory-bandwidth-ai-gpu-architecture-explained">GDDR7 or HBM3e VRAM</a> (1,008 GB/s on an RTX 4090, 1,792 GB/s on an RTX 5090, and 4,800 GB/s on an H200). Bridging those two islands sits a <a href="/tech/pcie-5-vs-pcie-4-lanes-directstorage-gpu-nvme-bottlenecks">PCIe Gen5 x16 interconnect</a> delivering just <strong>~64 GB/s unidirectional (~50–55 GB/s effective payload)</strong>.</p>
<p>UMA removes the island split by soldering <a href="/tech/lpddr5x-vs-lpddr6-ram-bandwidth-mobile-npu">LPDDR5X packages</a> millimetres from the SoC die (on-package substrates on Apple M-series, or dense 256-bit motherboard traces on AMD Strix Halo) using massively parallel memory channels governed by <code>bandwidth = bus_width_bytes &times; transfer_rate</code>:</p>
<ul>
  <li><strong>AMD Ryzen AI Max+ 395 (Strix Halo):</strong> Replaces standard 128-bit laptop DDR5 with a <strong>256-bit quad-channel LPDDR5X-8000</strong> bus (32 bytes &times; 8.0 GT/s = <strong>256 GB/s</strong> peak bandwidth) across up to <strong>128 GB</strong> unified memory, feeding 40 RDNA 3.5 Compute Units and a 50 TOPS XDNA 2 NPU.</li>
  <li><strong>Apple M4 Max:</strong> Scales to a <strong>512-bit LPDDR5X-8533</strong> bus (64 bytes &times; 8.533 GT/s = <strong>546 GB/s</strong>) across up to <strong>128 GB</strong> unified memory paired with a 40-core GPU.</li>
  <li><strong>Apple M4 Ultra / M3 Ultra:</strong> Bonds two Max dies via Apple's silicon-interposer <strong>UltraFusion</strong> bridge (2.5 TB/s die-to-die bandwidth via CoWoS-style silicon interposers), doubling the memory bus to <strong>1024-bit</strong> at <strong>819 GB/s</strong> across up to <strong>512 GB</strong> of unified RAM!</li>
</ul>
<p>Why don't discrete desktop GPUs simply ship with 128 GB of GDDR7? Electrical signal integrity and PCB economics forbid it: PAM3 GDDR7 runs at 28–32 Gbps per pin over short millimeter traces, capping each 32-bit DRAM chip at 2–3 GB. Even with clamshell dual-sided PCB mounting across a 512-bit bus (16 channels), discrete gaming cards max out at 32 GB—going to 96–141 GB forces expensive CoWoS silicon interposers and stacked HBM3e DRAM costing thousands of dollars per accelerator.</p>

<figure class="diagram-figure my-6">
  <img src="/posts/unified-memory-architecture-apple-silicon-amd-strix-halo-vs-pcie-vram-diagram.svg" alt="Four-stage architecture comparison between coherent zero-copy Unified Memory Architecture (Apple M4 Ultra and AMD Strix Halo) and discrete PCIe Gen5 GPU DMA VRAM transfers" width="1200" height="460" />
  <figcaption>Data movement physics: UMA passes virtual page pointers coherently inside shared LPDDR5X, whereas discrete GPUs must stage tensors through PCIe Gen5 DMA engines.</figcaption>
</figure>

<h2>2. Zero-Copy Shared Virtual Memory vs. PCIe DMA &amp; Offload Cliffs</h2>
<p>Because CPU and GPU sit on opposite sides of a PCIe root complex in discrete PCs, preparing an image, audio frame, or tokenized tensor on the CPU requires allocating pinned host pages, invoking a DMA transfer (<code>cudaMemcpyHostToDevice</code>), duplicating the tensor inside VRAM, and synchronizing barriers. Even worse, when a 70B Q4_K_M model (~42 GB) exceeds a 24 GB or 32 GB GPU's VRAM and spills just 10 layers onto CPU DDR5, every single token must cross the 64 GB/s PCIe bottleneck and drop down to ~85 GB/s CPU DDR5 speeds—crashing generation from 60 tokens/sec down to <strong>2–5 tokens/sec</strong>!</p>
<p>In UMA, CPU, GPU, and NPU share <strong>hardware-coherent page tables and System Level Cache (SLC)</strong> backed by the exact same physical LPDDR5X chips:</p>
<ul>
  <li><strong>Zero-Copy Pointer Handoffs:</strong> In Apple Metal (<code>MTLStorageModeShared</code>) and AMD ROCm/Vulkan Unified Memory, the CPU writes quantized weights or multimodal image buffers into RAM once and hands the exact virtual address pointer to GPU compute shaders without copying a byte. Unlike <code>MTLStorageModePrivate</code> (which allows GPU-exclusive lossless compression/tiling), <code>StorageModeShared</code> preserves hardware CPU-GPU cache coherence over the System Level Cache so dynamic KV caches and token samplers synchronize with microsecond overhead.</li>
  <li><strong>Effortless 70B–405B Capacity:</strong> A 128 GB Strix Halo mini-PC or MacBook Pro loads a 70B 4-bit (~42 GB) or 8-bit (~75 GB) model entirely in GPU-addressable unified memory—and a 512 GB M3/M4 Ultra loads DeepSeek-R1/V3 671B Q4 (~404 GB) on a single silent desk box drawing ~120–180 watts from the wall!</li>
</ul>

<div class="callout">
  <strong>SLC Contention Warning on UMA:</strong> Because CPU cores and GPU shader engines share the same System Level Cache (e.g., 48–96 MB SLC on Apple Max/Ultra or Infinity Cache / MALL on AMD) and the same LPDDR5X controllers, saturating all CPU threads with compilation or background video encoding directly steals memory bandwidth from GPU LLM token decoding—unlike a discrete GPU whose GDDR7 bus stays 100% isolated from host CPU traffic.
</div>

<h2>3. Why UMA Shines at Decode Yet Lags Dramatically in Prompt Prefill</h2>
<p>As detailed in our <a href="/tech/kv-cache-pagedattention-vllm-speculative-decoding-llm-latency-explained">LLM inference roofline analysis</a>, token decode at batch=1 is purely memory-bandwidth bound, while prompt prefill is compute-bound (FLOPS-limited). Comparing raw hardware specs exposes exactly where UMA shines and where discrete GPUs crush it:</p>
<ul>
  <li><strong>Decode Throughput (Tokens/sec):</strong> Streaming a 42 GB 70B-Q4 model at ~80% bus efficiency yields roughly <code>256 * 0.8 / 42 &approx; 4.9 tok/s</code> on Strix Halo, <code>546 * 0.8 / 42 &approx; 10.4 tok/s</code> on M4 Max, and <code>819 * 0.8 / 42 &approx; 15.6 tok/s</code> on M4 Ultra—completely usable interactive reading speed on models that won't even fit inside an RTX 5090! (On smaller 8B–14B models that <em>do</em> fit inside 32 GB GDDR7, however, an RTX 5090 at 1,792 GB/s runs ~3x faster than M4 Max and ~7x faster than Strix Halo.)</li>
  <li><strong>The Prompt Prefill Deficit (Time-to-First-Token):</strong> Discrete GPUs pack massive silicon dies with dedicated Tensor Cores inside 350W–600W thermal envelopes—an RTX 5090 delivers <strong>~419 FP16 / ~838 FP8 Tensor TFLOPS</strong>. By contrast, M4 Max delivers ~54 FP16 TFLOPS and Strix Halo delivers ~59 FP16 TFLOPS inside tight 70W–140W SoC packages. Quantifying prefill time via <code>TTFT &approx; (2 &times; active_params &times; prompt_tokens) / achieved_TFLOPS</code> makes the gap stark: feeding a 16,384-token repository prompt into a 32B model (~1.05 PFLOP of math) takes roughly <strong>3.5 seconds</strong> at 300 achieved TFLOPS on a discrete NVIDIA card versus <strong>30–45 seconds</strong> on UMA!</li>
</ul>

<pre><code># Roofline Prefill vs. Decode Estimator (Python)
def estimate_llm_timing(params_b, bytes_per_param, prompt_tok, bw_gb_s, tflops):
    model_gb = params_b * bytes_per_param
    # Prefill is compute-bound: ~2 * P * N FLOPs (assuming 65% compute efficiency)
    prefill_sec = (2 * params_b * 1e9 * prompt_tok) / (tflops * 0.65 * 1e12)
    # Decode is bandwidth-bound: stream model_gb per token (assuming 80% bus efficiency)
    decode_tok_s = (bw_gb_s * 0.80) / model_gb
    return round(prefill_sec, 1), round(decode_tok_s, 1)

print("70B Q4 @ 16K on M4 Max   :", estimate_llm_timing(70, 0.55, 16384, 546, 54))   # (65.4s prefill, 11.3 tok/s)
print("70B Q4 @ 16K on Strix H. :", estimate_llm_timing(70, 0.55, 16384, 256, 59))   # (59.8s prefill,  5.3 tok/s)
print("32B Q4 @ 16K on RTX 5090 :", estimate_llm_timing(32, 0.55, 16384, 1792, 419)) # ( 3.8s prefill, 81.5 tok/s)</code></pre>

<h2>4. Architecture Comparison: Strix Halo vs. Apple M4 Max/Ultra vs. RTX 5090 &amp; H200</h2>
<table>
  <thead>
    <tr>
      <th>Platform / SoC</th>
      <th>Memory Topology &amp; Max Pool</th>
      <th>Peak Memory Bandwidth</th>
      <th>Compute (FP16 Dense)</th>
      <th>Typical System Power</th>
      <th>Sweet-Spot AI Workload</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>AMD Strix Halo (395)</strong></td>
      <td>256-bit LPDDR5X UMA (128 GB)</td>
      <td>256 GB/s</td>
      <td>~59 TFLOPS</td>
      <td>70–120 W</td>
      <td>Budget 70B–100B local dev &amp; Linux ROCm/Vulkan</td>
    </tr>
    <tr>
      <td><strong>Apple M4 Max</strong></td>
      <td>512-bit LPDDR5X UMA (128 GB)</td>
      <td>546 GB/s</td>
      <td>~54 TFLOPS</td>
      <td>60–110 W</td>
      <td>Silent mobile MLX/llama.cpp up to 70B Q8</td>
    </tr>
    <tr>
      <td><strong>Apple M4 Ultra (M3U 512)</strong></td>
      <td>1024-bit LPDDR5X UMA (256–512 GB)</td>
      <td>819 GB/s</td>
      <td>~108 TFLOPS</td>
      <td>140–220 W</td>
      <td>Single-box 405B / DeepSeek 671B Q4 local serving</td>
    </tr>
    <tr>
      <td><strong>NVIDIA RTX 5090 (PCIe 5)</strong></td>
      <td>512-bit GDDR7 VRAM (32 GB)</td>
      <td>1,792 GB/s</td>
      <td>~419 TFLOPS (FP8 ~838)</td>
      <td>575 W GPU + Host</td>
      <td>Blazing prefill, diffusion, &amp; &le;32B high-speed inference</td>
    </tr>
    <tr>
      <td><strong>NVIDIA H200 SXM</strong></td>
      <td>6144-bit HBM3e VRAM (141 GB)</td>
      <td>4,800 GB/s</td>
      <td>~989 TFLOPS (FP8 ~1,979)</td>
      <td>700 W GPU</td>
      <td>Multi-user batched production &amp; FlashAttention-3</td>
    </tr>
  </tbody>
</table>

<h2>5. OS Page-Table Carving, Wired Limits &amp; Thermal Envelope Physics</h2>
<p>Even with 128 GB of physical UMA, operating systems deliberately restrict how much RAM the GPU may pin so the OS kernel and desktop GUI never deadlock from out-of-memory thrashing. Knowing how to tune GPU memory allocation flags unlocks full UMA capacity safely:</p>

<pre><code># 1. macOS (M4 Max/Ultra): Raise wired GPU limit on a 128 GB Mac to 114 GB
sudo sysctl iogpu.wired_limit_mb=116736

# 2. Linux (AMD Strix Halo): Expand GTT / TTM addressable GPU pool via kernel cmdline
# Allows ROCm/Vulkan llama.cpp to map ~112+ GB dynamically without static BIOS carving
amdgpu.gttsize=114688 ttm.pages_limit=29360128</code></pre>

<p>On Windows Strix Halo laptops and mini-PCs, AMD Adrenalin exposes <strong>Variable Graphics Memory</strong> (or BIOS UMA Frame Buffer Size) so DirectML/Vulkan runtimes see a contiguous dedicated VRAM partition (e.g., 96 GB dedicated GPU + 32 GB OS RAM on a 128 GB host). Under Linux, leaving the BIOS UMA frame buffer minimal (512 MB–4 GB) lets the kernel's AMDGPU Translation Table Manager (TTM) and IOMMU Shared Virtual Addressing (SVA) pin GTT memory dynamically on demand—meaning non-AI desktop apps still enjoy all 128 GB of RAM when llama.cpp or vLLM is closed.</p>
<p>Similarly, frameworks like Apple <strong>MLX</strong> take advantage of lazy evaluation and <code>MTLStorageModeShared</code> buffers to fuse elementwise operations across shared LPDDR5X pages without explicit host-to-device synchronization fences, whereas CUDA graphs and FlashAttention-3 kernels on discrete GPUs extract far higher occupancy from dedicated SRAM and Tensor Memory pipelines. Finally, consider <strong>thermal envelope physics and system cost-per-gigabyte</strong>: discrete GPUs isolate 400–700 watts of silicon heat onto dedicated multi-slot vapor chambers while CPU and DDR5 cool separately, whereas building a multi-GPU 96–128 GB discrete rig out of three or four used RTX 3090 cards demands a 1,600W PSU, PCIe bifurcation risers, noisy blower fans, and constant Tensor-Parallelism synchronization. In a compact UMA laptop or mini-PC sharing a 90W–140W package power budget, sustained prompt prefill heats the shared SoC die and throttles CPU boost clocks if cooling fans saturate—making <a href="/tech/npu-quantization-int4-int8-fp16-gguf-mobile-llm-inference-explained">4-bit GGUF/MLX quantization</a> and aggressive prompt prefix caching just as valuable on unified memory systems as on data-center GPUs. Choose discrete PCIe GPUs when heavy prefill, multi-user batching, or image/video diffusion dominates; choose high-bandwidth UMA when silent sub-150W 70B–405B local inference matters most, pairing it with offline IDE tools covered in our <a href="/apps/best-free-local-coding-ai-ide-assistants-continue-cline-ollama-vscode">offline AI coding assistants guide</a>.</p>
""",
    },
]


if __name__ == "__main__":
    svg_errs = check_svg_limits(POSTS)
    meta_errs = check_meta_and_word_counts(POSTS)
    if svg_errs or meta_errs:
        sys.exit(1)
    save_batch(POSTS, PLANNED_ROUTES)
    print("ALL 5 TECH POSTS (702-706) SAVED SUCCESSFULLY!")
