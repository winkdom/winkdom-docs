---
title: Move mirrored media to a new storage target
slug: move-a-storage-target
excerpt: Restore remote-only originals and verify each move before retiring the old bucket.
collection: Winkdom Media
section: Configuration
section_order: 30
order: 10
status: publish
---

## Decide whether a move is needed

Provider, endpoint, region, bucket, and object prefix identify a storage target. Rotating access keys or changing a public delivery address can keep the same target when the settings still reach the same objects.

## Move to a different target

1. Pause local cleanup and run an integrity audit while the original target is still configured.
2. Restore remote-only attachments to local storage before changing the settings. Keep the original target available while you confirm that the original files can be read.
3. Save the new storage destination and run **Retarget local-capable attachments**. Review the blocked results for files with missing local originals.
4. Audit the new target and test representative images, including their responsive sizes, on published pages. Resume cleanup only after verification. Retain the old objects until the move is complete and your retention requirements are met.

Protected Community media deserves a separate review. Its storage target and credentials may be separate from public media, and its bucket must remain private.
