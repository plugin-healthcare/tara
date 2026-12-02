# Search and share project working documents

Status: investigation and proposed experiment, 2026-12-02.
Keep the existing `.agents/{plan,design,review,memory,runbooks}` names regardless of storage or reader.
Separate three decisions: which documents to publish, how to find them and how a harness reads them.

## What we measured

The five local folders contained 47 non-index Markdown documents totaling 502,057 bytes.
Sixteen were handovers in `memory/`, which this repository ignores.
Only 19 non-index documents were Git-tracked, totaling 349,620 bytes in the working tree.
An in-memory [SQLite FTS5](https://www.sqlite.org/fts5.html) trial returned the remote catalog design second for `remote catalog` on the tracked subset.
Searching for `working docs` found two documents even though neither contained that literal substring, because full-text search tokenizes punctuation.
The best local hit for `prompt discovery` was an ignored handover; a shared index must not expose it just to improve search results.
These probes establish feasibility, not overall relevance or a growth rate.

## Choose one authoritative location per document

| Location | Best fit | Sharing rule |
| --- | --- | --- |
| Local files | Scratch notes and personal handovers | Private unless deliberately published. |
| Git | Plans, design decisions and runbooks that should be reviewed alongside code | Use existing project tracking policy. |
| Optional S3-compatible store | Team handovers, historical reviews and records shared across repos or machines without a code commit | Explicitly publish selected documents to a private, project-scoped prefix. |

Preserve the relative path as part of the object key, for example `<team>/<project>/.agents/review/<filename>.md`.
Use an opaque project ID if repository names are sensitive.
Do not treat `.gitignore` as an upload list or use a blanket directory sync.
An ignored file can be deliberately shared, but only through an explicit publish selection that previews the files and destination.
Do not publish transcripts, credentials, private harness memory or a local search database.
Use scoped identities for separate read and publish access, enforced encryption in transit and at rest, and a retention policy covering prior object versions.
Do not store access keys in project configuration.

For S3-authoritative records, a local checkout is a cache, not a second independently writable master.
Create objects conditionally and require the last observed ETag when updating a mutable document so simultaneous writers cannot silently lose work.
On conflict, report the differing revision and let the publisher reconcile it.
[S3 conditional writes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html) prevent stale updates; [object versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html) allows recovery but does not prevent conflicts.
Verify both capabilities with the actual S3-compatible provider before enabling updates.

## Search first; add relationships where they help

Start with `git grep` for exact references and compare it with a disposable FTS5 index of Markdown sections.
Return a short snippet, folder, relative path, heading and source revision so a reader can open the evidence.
Index approved S3 objects only; scope caches to the project and reader, and remove stale entries after edits, deletions or access changes.
Do not place a live, writable SQLite database in S3 or serve cached results after authorization expires.
Use explicit Markdown links for backlinks between designs, plans and reviews before requiring authors to maintain graph metadata.
[GraphRAG](https://microsoft.github.io/graphrag/) extracts entities and builds summaries; neither its operating cost nor its relevance advantage has been established for this corpus.

Expose the same lookup optionally through one read-only MCP search tool and [MCP resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) for authorized document sections.
Bind the server to a configured project scope; accept neither arbitrary filesystem paths nor arbitrary bucket URIs.
Apply access checks before returning names, counts, snippets or links, and again on resource reads.
Keep publish and delete outside the retrieval interface.
This project-scoped service must not share an access boundary with the public skills catalog.

## Pilot decision

Collect ten real lookup questions with expected source documents, including a paraphrase and a question that follows a review back to its plan.
Compare top-three retrieval and time to reach the supporting passage for text search, FTS5 and FTS5 with explicit backlinks.
Choose the simplest method that meets the team's retrieval needs; consider embeddings or graph extraction only for named failures that remain.
Separately test shared storage with two authorized readers, a denied identity, conflicting edits, deletion and an expired cache.
Use synthetic documents for that test; this investigation did not create a bucket, upload a document or deploy a server.
