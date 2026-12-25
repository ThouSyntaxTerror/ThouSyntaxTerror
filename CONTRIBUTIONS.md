# Open-source contributions

Atharv More · [ThouSyntaxTerror](https://github.com/ThouSyntaxTerror)

**25 December 2026** · Seven merged pull requests, seven open pull requests and seven code reviews.
Test counts reflect local runs. Each pull request links to its latest CI and review status.

## Contribution record

| Area | Project | Contribution and evidence | Status |
| --- | --- | --- | --- |
| Multimodal ML | Sentence Transformers | [Issue #3722](https://github.com/huggingface/sentence-transformers/issues/3722#issuecomment-7998071854) · Verified CLIP output order against individual encodings at batch sizes 1 and 2 and reproduced the error at 3 | Reproduction posted |
| Linux | Flatpak | [Review of #7047](https://github.com/flatpak/flatpak/pull/7047#pullrequestreview-6482011088) · Suggested a user-only runtime fixture to detect skipped installations in `list --unused` | Source review submitted |
| Machine learning | Sentence Transformers | [PR #4646](https://github.com/huggingface/sentence-transformers/pull/4646) · Float16 clustering at the cosine threshold | **Merged** |
| Game engines | python-chess | [PR #1246](https://github.com/niklasf/python-chess/pull/1246) · Single-CPU UCI analysis | **Merged** |
| Machine learning | Sentence Transformers | [PR #4669](https://github.com/huggingface/sentence-transformers/pull/4669) · Keep unlabeled candidates out of evaluation labels | **Merged** |
| Database reliability | sqlite-utils | [PR #1107](https://github.com/simonw/sqlite-utils/pull/1107) · Recover from failed implicit commits | Open |
| Async programming | python-chess | [PR #1248](https://github.com/niklasf/python-chess/pull/1248) · Preserve shared analysis results after cancellation | **Merged** |
| Databases | sqlite-utils | [Review of #1105](https://github.com/simonw/sqlite-utils/pull/1105#pullrequestreview-6443446247) · Reproduced a link to the wrong tag with foreign keys enabled | Review submitted |
| Retrieval | Sentence Transformers | [Review of #4634](https://github.com/huggingface/sentence-transformers/pull/4634#pullrequestreview-6443471345) · Checked ranking stability across query and corpus chunk sizes | Review submitted |
| Game engines | python-chess | [PR #1247](https://github.com/niklasf/python-chess/pull/1247) · Preserve per-CPU lines and per-move refutations | **Merged** |
| AI tooling | Ollama Python | [PR #882](https://github.com/ollama/ollama-python/pull/882) · Empty web search responses | Open |
| Retrieval | BM25S | [PR #253](https://github.com/xhluca/bm25s/pull/253) · Repeated cutoffs in BEIR evaluation | Open |
| Retrieval | BM25S | [PR #256](https://github.com/xhluca/bm25s/pull/256) · Compact storage for non-contiguous tokenizer IDs | Open |
| Retrieval | BM25S | [Review of #252](https://github.com/xhluca/bm25s/pull/252#pullrequestreview-6442696911) · Checked top-k ties and reproduced a ranking change after reload | Review submitted |
| Application security | Yelp detect-secrets | [PR #1029](https://github.com/Yelp/detect-secrets/pull/1029) · Precision for plugins with zero false positives | Open |
| Developer tools | rattle-doctor | [PR #2](https://github.com/Zdgsd/rattle-doctor/pull/2) · AnTT primer paths | **Merged** |
| Application security | Yelp detect-secrets | [PR #1030](https://github.com/Yelp/detect-secrets/pull/1030) · Audit counts for unknown types | Open |
| Developer tools | rattle-doctor | [PR #3](https://github.com/Zdgsd/rattle-doctor/pull/3) · Windows ARM64 diagnostics | **Merged** |
| Python / databases | [sqlite-utils](https://github.com/simonw/sqlite-utils) | [Issue #1057](https://github.com/simonw/sqlite-utils/issues/1057) and [PR #1058](https://github.com/simonw/sqlite-utils/pull/1058): lowercase blob-default decoding with regression tests | PR open; not merged |
| AI / ML | [Sentence Transformers](https://github.com/huggingface/sentence-transformers) | [Review of #4561](https://github.com/huggingface/sentence-transformers/pull/4561#pullrequestreview-6320865674) · Reproduced route-dependent embedding dimensions in an empty-batch fix | PR closed without merge |
| Application security | [detect-secrets](https://github.com/Yelp/detect-secrets) | [Review of #859](https://github.com/Yelp/detect-secrets/pull/859#pullrequestreview-6320865501): verified a cross-plugin change to credential extraction and baseline hashes | Review submitted |
| Software testing | sqlite-utils | [Review of #799](https://github.com/simonw/sqlite-utils/pull/799#pullrequestreview-6317873617): identified ineffective integer regression coverage | Author updated tests; independently verified |

## Machine learning and retrieval

### Sentence Transformers · Clustering at a cosine threshold

A half-precision model gave two sentences a cosine similarity of **0.74984**.
The clustering function grouped them at a cutoff of **0.75** because its
normalization rounded the score up. [The patch](https://github.com/huggingface/sentence-transformers/pull/4646)
uses the same tensor conversion as `cos_sim` before normalization. This increases
working memory for half-precision inputs.

With a local `StaticEmbedding` model on CPU, the pair now stays apart at 0.75
and clusters at 0.749. The retrieval and similarity modules had **338 passes,
30 skips and one deselected test**. Ruff checks passed. GPU behavior and the
full suite remain untested.

[Merged on 21 December](https://github.com/huggingface/sentence-transformers/commit/260eaac3e98c176bb2ee3825468bf9de75b2a590).
[Tom Aarsen independently tested the fix](https://github.com/huggingface/sentence-transformers/pull/4646#issuecomment-7915240242)
on 50,000 Quora questions with float16 `all-MiniLM-L6-v2`. The number of community
members scoring below 0.75 against their center fell from **13 to 0** in that run.

### Sentence Transformers · Paraphrase evaluation

[PR #4669](https://github.com/huggingface/sentence-transformers/pull/4669) replaces
lookups that silently stored missing labels. Scoring all pairs of 400 sentences
grew the label map from 2 entries to 159,600. With the patch it stayed at 2,
with identical average precision. All 18 evaluator tests passed on CPU.

[Tom Aarsen reproduced the growth and verified the scores](https://github.com/huggingface/sentence-transformers/pull/4669#issuecomment-7916650702).
The [fix merged on 21 December](https://github.com/huggingface/sentence-transformers/commit/c32f5166677c998a768de33d9635fb45254c5b75).

### Ollama Python · Web searches with no matches

The [API schema](https://github.com/ollama/ollama/blob/8a71c43b48a2f3adc89651b62d0ee95060f08cea/docs/openapi.yaml#L1716-L1724)
allows a search with no matches to return `{"results": null}`. The Python SDK
raised a validation error. [The patch](https://github.com/ollama/ollama-python/pull/882)
keeps the key required, preserves null as `None` and updates two examples
that iterate over the results.

All **10 focused tests** passed. Both sync and async clients also handled
mocked responses without a live API call. The full suite had **154 passes and
eight failures**. All eight image and blob file tests also failed on the
unchanged Windows checkout.

### BM25S · Repeated evaluation cutoffs

Asking for rank 1 twice gave a perfect one-query run **2.0** for NDCG, MAP,
recall and precision. With three perfect queries it gave **0.66667**. The
evaluator accumulated and divided the same metric twice.
[The fix](https://github.com/xhluca/bm25s/pull/253) keeps each cutoff once, in request order.

All three BEIR utility tests passed. Six comparisons with `pytrec-eval-terrier`
matched the distinct-cutoff results across one to three queries and two rankings.
The UTF-8 Windows core run had **172 passes, two skips and three failures**.
The same tie-ordering and line-ending failures reproduced on the unchanged base.

### BM25S · Indexing a subset of a tokenizer vocabulary

An index built from IDs 10, 42 and 1,000,000 crashed because the scorer used
external IDs as offsets into a four-column array. [PR #256](https://github.com/xhluca/bm25s/pull/256)
maps those IDs to contiguous columns and rebuilds the same mapping from the saved
vocabulary. Queries keep their original IDs. Compact indexes require the vocabulary
on load and a temporary copy of the remapped corpus during indexing.

All **400 randomized weighted score comparisons** matched a dense-ID reference
across five BM25 variants and both NumPy and SciPy matrix builders. All nine
Numba tests passed. The core suite had 174 passes, two skips and the same three
failures as the unchanged base (one tie-order check and two Windows newline checks).

### BM25S · Top-k review

On [#252 at e274c31](https://github.com/xhluca/bm25s/pull/252#pullrequestreview-6442696911),
NumPy and Numba passed 28,428 checks against a full sort, covering every array
of length 1 through 6 over {-1, 0, 1} and every valid k. A separate check found
that a tokenized query switched from document 1 to document 0 after a JSON
round trip. I shared a reproduction and linked the related persistence fix.
On 22 December, the author reported removing ID handling from the
[revised patch](https://github.com/xhluca/bm25s/pull/252/commits/1705cd28ca2c30539bdaffd95c32c07e5486b93c)
to keep the change focused on top-k selection.

## Chess engine integration

The [UCI protocol](https://backscattering.de/chess/uci/) lets a single-CPU engine omit
the CPU number. Given `info currline e2e4 e7e5 depth 8`, python-chess tried to
convert `e2e4` to an integer and lost the line. [PR #1246](https://github.com/niklasf/python-chess/pull/1246)
preserves the first move and assigns the line to CPU 1. The regression covers
both moves and the trailing depth. The engine suite had **29 passes and 11 skips**.

[Merged on 20 December](https://github.com/niklasf/python-chess/pull/1246).

### Cancelling a wait during analysis

Cancelling one task waiting for an engine result also cancelled the shared
future. [PR #1248](https://github.com/niklasf/python-chess/pull/1248) uses
`asyncio.shield` so the other callers can still receive the move or engine error.
The regression covers concurrent and later callers. A separate mock engine
test exercised 100 cancellation cycles, alternating normal stops and connection
loss. The suite had 331 passes and 25 skips.

### Multiple analysis messages

[PR #1247](https://github.com/niklasf/python-chess/pull/1247) keeps the latest line
for each CPU and each refuted move across separate engine messages. The regression
also checks that individual streamed messages stay unchanged. The local suite
had **331 passes and 25 skips**.

## Security and developer tools

### Yelp detect-secrets · Historical audit reports

A single unrecognized result type raised `KeyError` when formatting audit statistics.
[PR #1030](https://github.com/Yelp/detect-secrets/pull/1030) keeps a separate count
for each unknown type. A synthetic baseline exercises both JSON and text output.
All **37 audit tests passed**. The change only applies after a baseline loads.

### rattle-doctor · Windows ARM64

An emulated shell can report x86_64 on an ARM64 host. [PR #3](https://github.com/Zdgsd/rattle-doctor/pull/3)
checks Windows architecture hints and points users to the QEMU registration in WSL2.
Seven simulated configurations passed in Git Bash. Physical ARM64 hardware and
WSL2 remain unverified.

### Yelp detect-secrets · Audit precision

A plugin with one true positive and no false positives reported **0.0** precision.
[The fix](https://github.com/Yelp/detect-secrets/pull/1029) checks whether any
labelled findings exist before dividing. The all-true case now scores **1.0**,
while all-false and unlabelled cases still score **0.0**. All **37 audit tests**
passed. With the project's pinned test dependencies and LF line endings, the
full suite had **1,034 passes, six expected failures and 23 warnings**.
The change leaves detection rules and baseline data untouched.

### rattle-doctor · AnTT primer check

[rattle-doctor](https://github.com/Zdgsd/rattle-doctor) is a community tool for
Anthropic's Rattle research preview. Its first-run check looked for `src/Toy.antt`
from inside `src`. A relative checkout also broke the path to the checker.
[The patch](https://github.com/Zdgsd/rattle-doctor/pull/2) runs both lookups from
the checkout's `antt` directory.

The regression test uses a stand-in executable to verify the arguments and
file location. Relative and absolute paths containing spaces passed in Git Bash,
as did the existing harness tests. This check did not build AnTT or verify a proof.

## AI / ML · Embedding shape review

**Problem.** PR #4561 proposes preserving dimensions for empty embedding batches.
With a Router model, its empty-output code reads the first route's width instead
of the route selected by `encode_document()`. A document batch can therefore have
different dimensions depending on whether it is empty.

**Verification.** On reviewed head `80300b6`, a local model built with the standard
`Router` and `BoW` modules produced `(0, 2)` for `encode_document([])` and `(1, 3)`
for `encode_document(['hello'])`. Concatenation raised `ValueError`. The model used
two query vocabulary entries and three document vocabulary entries. It required
no pretrained weights, training run, GPU, or Hub connection.

**Contribution.** Submitted a runnable public-interface reproduction and pointed
to the existing route-aware follow-up in
[PR #4549](https://github.com/huggingface/sentence-transformers/pull/4549), rather
than opening a competing fix. The review asks that the same task/modality-aware
resolution and regression coverage be applied to #4561.

**Skills demonstrated.** PyTorch tensor shapes, embedding APIs, asymmetric
encoders, edge-case testing, and reading changes across related PRs. These apply
to retrieval and ML application pipelines where batches can become empty after
filtering.

**Limits.** This was a focused CPU reproduction on Windows / Python 3.12 with Hub
offline mode enabled. No full Sentence Transformers test suite was run. The
example tests an API contract; it is not a retrieval-quality benchmark or a
production deployment. On 15 December the [maintainer closed the PR](https://github.com/huggingface/sentence-transformers/pull/4561)
and recommended that callers skip empty batches.

## Application security: secret-scanner compatibility

**Problem.** PR #859 replaces capture-group extraction with `match.group(0)` in
the shared regex detector. Some plugins intentionally capture only the secret,
so the change reaches beyond the GitHub token issue it is meant to fix.

**Verification.** At reviewed head `de43fe5`, the Basic Auth plugin extracted
`://alice:syntheticPassword123@` from a synthetic URL. Upstream extracted only
`syntheticPassword123`. Comparing the same file and password confirmed that
`secret_hash` also changed. Existing Basic Auth baseline entries would therefore
no longer match those unchanged credentials.

The existing Basic Auth and GitHub plugin tests passed: **9 passed**. That shows
why a regression asserting the actual extracted value and hash is useful in
addition to checking finding counts.

**Contribution.** Submitted the reproduction and suggested keeping the fix local
to the token regexes by using non-capturing structural groups. Linked the
existing narrower approach in
[PR #1016](https://github.com/Yelp/detect-secrets/pull/1016).

**Skills demonstrated.** Defensive code review, regex capture semantics,
secret-scanning baselines, compatibility analysis, and synthetic security tests.
The work is relevant to application security and developer security tooling.

**Limits.** No real credentials, third-party scans, or credential-verification
requests were used. This is a compatibility review, not a vulnerability finding,
penetration test, CVE, or bug-bounty result. The full suite was not run. No author
response or accepted change is claimed.

## Database reliability · Failed implicit commits

[Issue #1106](https://github.com/simonw/sqlite-utils/issues/1106) reproduces a
failed commit that left a pending write on the connection. Later writes joined
that transaction and could be lost on close. [PR #1107](https://github.com/simonw/sqlite-utils/pull/1107)
extends the rollback guard to automatic commits while preserving caller-owned
transactions.

Both new regressions failed on the original code. They cover a deferred foreign
key and a second connection holding a read lock. In 100 lock-contention cycles,
the reader saw every subsequent successful write and no failed rows. The full
suite had 1,884 passes, 23 skips and 32 warnings.

## Python / databases: blob-default decoding

**Problem.** SQLite accepts both `x'00ff'` and `X'00ff'` as blob literals, but
`Table.default_values` decoded only the uppercase spelling. Lowercase defaults
were returned as SQL text instead of Python bytes, disagreeing with the value
SQLite actually inserted.

**Change.** Proposed a case-insensitive check of the two-character blob prefix,
with four real SQLite tests covering lowercase/uppercase prefixes and
empty/nonempty values. No schema or stored-data modification is introduced.

**Verification.** The two lowercase cases failed before the fix while the two
uppercase controls passed. After the change:

- Introspection module: **64 passed**.
- Full local suite: **1,800 passed, 23 skipped**.
- Black and Flake8 on changed files, plus `git diff --check`: passed.

**4.4 integration check** · Applied the same commit to a separate checkout of
[release 4.4](https://github.com/simonw/sqlite-utils/commit/ede1f8ff4d8b0c3de3559bebe92ee57c2d2bc564).
The patch applied cleanly. The full suite had **1,886 passes, 23 skips and
32 warnings**. The submitted branch remains unchanged.

**Skills demonstrated.** Root-cause debugging, SQLite type semantics, regression
tests, minimal patches, and reporting validation honestly.

**Limits.** Tested on Windows / CPython 3.12. The suite emitted 32 Click
`isolated_filesystem` deprecation warnings from existing tests. Other operating
systems, Python versions, and optional functionality behind skipped tests were
not verified locally. At submission, hosted checks required maintainer approval
and the documentation-preview workflow had a startup failure with no jobs
exposed. [PR #1058](https://github.com/simonw/sqlite-utils/pull/1058) remains open.

## Software testing: a review that changed the tests

**Finding.** The negative-integer fix in PR #799 initially added `-5` to an
equality-only test. Python considers `-5.0 == -5` true, so that test passed even
when the decoder returned the wrong type. The unchanged decoder also rounded
`-9007199254740993` to `-9007199254740992.0`.

**Verified interaction.** After the review, the PR author pushed
[commit f8dcc65](https://github.com/simonw/sqlite-utils/commit/f8dcc65d6c745f4c13f0bc00ddadf31eb2ed198c).
It adds an explicit `int` type assertion and cases for `-5`,
`-9007199254740993`, and SQLite's minimum signed 64-bit integer.

**Independent check.** All **3 new tests passed** with the PR's decoder and
**all 3 failed** when run with the unchanged upstream decoder. The type assertion
catches values that remain numerically equal; the large non-power-of-two value
also exposes actual precision loss.

**Skills demonstrated.** Reviewing tests for effectiveness, floating-point
precision, boundary cases, and constructive technical feedback.

**Limits.** The author wrote the follow-up commit. This record claims the review
and verification of their patch. PR #799 is still open.

**[4.4 follow-up](https://github.com/simonw/sqlite-utils/pull/799#pullrequestreview-6426399184)** ·
The new release conflicts with the PR in the decoder and its tests. I tested
a local resolution that keeps the release's escaped-quote handling alongside
the integer fix. All **96 introspection tests** passed. I shared the resolution
with the author and left their branch untouched.

## Code reviews · 21 December

**sqlite-utils #1105.** All 13 existing tests passed. In a separate case, a new tag
with slug `two` received row ID 2. The relationship silently pointed to an existing
tag with slug `2`, so SQLite accepted the foreign key. Passing `pk="slug"` linked
the correct tag. I shared the reproduction and the working comparison.

**Sentence Transformers #4634.** I compared 1,224 top-five rankings against an
independent sort on CPU. The 17 queries and 53 documents included tied scores
and shuffled string IDs. Rankings and metrics stayed stable across dense and
cached sparse inputs, two scoring functions and 18 chunk-size combinations.
I did not measure peak memory or GPU performance.

## Attribution and status

Contributions were submitted through **ThouSyntaxTerror**. AI assistance was
disclosed in the relevant issue, pull requests and reviews. No AI co-author was
added to these commits. Tests used synthetic inputs and public test fixtures.
No private project source or operational data was published.

Statuses are a dated snapshot, not an automatically updated feed. Public links
above are the source of truth for later reviews, checks, and merges.
